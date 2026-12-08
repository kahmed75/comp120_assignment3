
from abc import ABC, abstractmethod

# -----------------------------
# Vehicle parent class
# -----------------------------
class Vehicle(ABC):

    def __init__(self, canvas, x, y, width, height, speed, color):

        self.canvas = canvas
        self.width = width
        self.height = height
        self.speed = speed

        # Create vehicle rectangle
        self.vehicle = self.canvas.create_rectangle(
            x,
            y,
            x + width,
            y + height,
            fill=color
        )

    # Get vehicle position
    def get_position(self):
        return self.canvas.coords(self.vehicle)

    # Abstraction
    @abstractmethod
    def move(self):
        pass


# -----------------------------
# Car child class
# -----------------------------
class Car(Vehicle):

    # Polymorphism: move right
    def move(self):

        self.canvas.move(self.vehicle, self.speed, 0)

        position = self.get_position()

        # Reset car when it leaves the screen
        if position[0] > 600:

            y = position[1]

            self.canvas.coords(
                self.vehicle,
                -self.width,
                y,
                0,
                y + self.height
            )


# -----------------------------
# Truck child class
# -----------------------------
class Truck(Vehicle):

    # Polymorphism: move left
    def move(self):

        self.canvas.move(self.vehicle, -self.speed, 0)

        position = self.get_position()

        # Reset truck when it leaves the screen
        if position[2] < 0:

            y = position[1]

            self.canvas.coords(
                self.vehicle,
                600,
                y,
                600 + self.width,
                y + self.height
            )
