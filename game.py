import tkinter as tk
from player import Player
from vehicle import Car, Truck

# -----------------------------
# Game settings
# -----------------------------
WIDTH = 600
HEIGHT = 400


# -----------------------------
# Game class
# -----------------------------
class Game:

    def __init__(self):

        # Create the GUI window
        self.window = tk.Tk()
        self.window.title("Cross the Road")
        self.window.geometry("600x400")

        # Create the game canvas
        self.canvas = tk.Canvas(
            self.window,
            width=WIDTH,
            height=HEIGHT,
            bg="lightgreen"
        )

        self.canvas.pack()

        # Create the road
        self.create_road()

        # Create the player
        self.player = Player(self.canvas, WIDTH, HEIGHT)

        # Create the vehicles
        self.car1 = Car(self.canvas, 50, 85, 80, 40, 5, "red")
        self.truck = Truck(self.canvas, 450, 175, 120, 40, 3, "orange")
        self.car2 = Car(self.canvas, 250, 265, 80, 40, 5, "red")

        # Store the vehicles in a list
        self.vehicles = [self.car1, self.truck, self.car2]

        # Display score
        self.score_text = self.canvas.create_text(
            70, 20,
            text="Score: 0",
            font=("Arial", 16)
        )

        # Display lives
        self.lives_text = self.canvas.create_text(
            530, 20,
            text="Lives: 3",
            font=("Arial", 16)
        )

        # Connect keyboard keys to player methods
        self.window.bind("<Left>", self.player.move_left)
        self.window.bind("<Right>", self.player.move_right)
        self.window.bind("<Up>", self.player.move_up)
        self.window.bind("<Down>", self.player.move_down)

    # -----------------------------
    # Create the road
    # -----------------------------
    def create_road(self):

        self.canvas.create_rectangle(
            0, 60, WIDTH, 330,
            fill="gray"
        )

        # Create lane markings
        self.canvas.create_line(
            0, 150, WIDTH, 150,
            fill="white",
            dash=(15, 10)
        )

        self.canvas.create_line(
            0, 240, WIDTH, 240,
            fill="white",
            dash=(15, 10)
        )

        # Display finish area
        self.canvas.create_text(
            300, 45,
            text="FINISH",
            font=("Arial", 14)
        )

        # Display starting instructions
        self.canvas.create_text(
            100, 365,
            text="Use arrow keys",
            font=("Arial", 12)
        )

    # -----------------------------
    # Check collision
    # -----------------------------
    def check_collision(self, vehicle):

        vehicle_position = vehicle.get_position()
        player_position = self.player.get_position()

        # Check if the vehicle touches the player
        if (vehicle_position[2] >= player_position[0] and
            vehicle_position[0] <= player_position[2] and
            vehicle_position[3] >= player_position[1] and
            vehicle_position[1] <= player_position[3]):

            return True

        return False

    # -----------------------------
    # Update score and lives
    # -----------------------------
    def update_display(self):

        self.canvas.itemconfig(
            self.score_text,
            text="Score: " + str(self.player.get_score())
        )

        self.canvas.itemconfig(
            self.lives_text,
            text="Lives: " + str(self.player.get_lives())
        )

    # -----------------------------
    # Game loop
    # -----------------------------
    def game_loop(self):

        # Polymorphism: each vehicle uses its own move()
        for vehicle in self.vehicles:

            vehicle.move()

        # Check for collisions with vehicles
        for vehicle in self.vehicles:

            if self.check_collision(vehicle):

                self.player.lose_life()
                self.player.reset()

                break

        # Get the player position
        player_position = self.player.get_position()

        # Check if the player has crossed the road
        if player_position[3] <= 60:

            self.player.add_score()
            self.player.reset()

        # Update score and lives
        self.update_display()

        # Check if player has lost
        if self.player.get_lives() <= 0:

            self.end_game("GAME OVER")
            return

        # Check if player has won
        if self.player.get_score() >= 5:

            self.end_game("YOU WIN!")
            return

        # Run game loop again after 50 milliseconds
        self.window.after(50, self.game_loop)

    # -----------------------------
    # End the game
    # -----------------------------
    def end_game(self, message):

        self.canvas.create_text(
            WIDTH / 2,
            HEIGHT / 2,
            text=message,
            font=("Arial", 30),
            fill="white"
        )

        # Disable player movement
        self.window.unbind("<Left>")
        self.window.unbind("<Right>")
        self.window.unbind("<Up>")
        self.window.unbind("<Down>")

    # -----------------------------
    # Start the game
    # -----------------------------
    def start(self):

        self.game_loop()
        self.window.mainloop()