# -----------------------------
# Player class
# -----------------------------
class Player:

    def __init__(self, canvas, width, height):

        self.canvas = canvas
        self.width = width
        self.height = height

        # Player settings
        self.size = 30
        self.speed = 20
        self.start_x = 280
        self.start_y = 350

        # Encapsulation: private attributes
        self.__score = 0
        self.__lives = 3

        # Create the player rectangle
        self.player = self.canvas.create_rectangle(
            self.start_x,
            self.start_y,
            self.start_x + self.size,
            self.start_y + self.size,
            fill="blue"
        )

    # -----------------------------
    # Move player
    # -----------------------------
    def move(self, x, y):

        position = self.canvas.coords(self.player)

        # Make sure the player stays inside the window
        if (position[0] + x >= 0 and
            position[2] + x <= self.width and
            position[1] + y >= 0 and
            position[3] + y <= self.height):

            self.canvas.move(self.player, x, y)

    def move_left(self, event):
        self.move(-self.speed, 0)

    def move_right(self, event):
        self.move(self.speed, 0)

    def move_up(self, event):
        self.move(0, -self.speed)

    def move_down(self, event):
        self.move(0, self.speed)

    # -----------------------------
    # Reset player position
    # -----------------------------
    def reset(self):

        self.canvas.coords(
            self.player,
            self.start_x,
            self.start_y,
            self.start_x + self.size,
            self.start_y + self.size
        )

    # Get the current player position
    def get_position(self):
        return self.canvas.coords(self.player)

    # -----------------------------
    # Encapsulation methods
    # -----------------------------
    def add_score(self):
        self.__score += 1

    def lose_life(self):
        if self.__lives > 0:
            self.__lives -= 1

    def get_score(self):
        return self.__score

    def get_lives(self):
        return self.__lives