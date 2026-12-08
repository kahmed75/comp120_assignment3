# Game Name: Cross the Road

## Group Members:
- Kareem Ahmed

## Game Description and Objective:

Cross the Road is a simple Python game developed using Tkinter and Object-Oriented Programming (OOP).

The player controls a blue square and must navigate across a road while avoiding moving cars and trucks. The objective of the game is to successfully cross the road five times before losing all three lives.

## Game Rules:

- The player starts at the bottom of the screen with three lives and a score of zero.
- Red cars move from left to right.
- Orange trucks move from right to left.
- The player must avoid touching the moving vehicles.
- If the player touches a vehicle, one life is lost and the player returns to the starting position.
- Each successful crossing increases the player's score by one.
- After each successful crossing, the player returns to the starting position.
- The player wins the game after successfully crossing the road five times.
- The player loses the game when all three lives are lost.

## Instructions for Running the Game:

1. Make sure Python with Tkinter support is installed on your computer.
2. Download or open the project folder.
3. Open the project folder in Visual Studio Code.
4. Open a terminal inside the project folder.
5. Run the main.py file using `python main.py`.
6. The game window will open.

No additional third-party Python libraries are required.

## Game Controls:

- **Up Arrow:** Move the player up.
- **Down Arrow:** Move the player down.
- **Left Arrow:** Move the player left.
- **Right Arrow:** Move the player right.

Use the arrow keys to move the blue square across the road. Avoid the moving vehicles and reach the finish area at the top of the screen.

## Main Classes and Responsibilities:

### Game
Creates the game window, runs the game loop, checks for collisions and determines if the player wins or loses.

### Player
Controls the player's movement, score and lives. It also resets the player's position when needed.

### Vehicle
The parent class that stores common attributes of cars and trucks, such as their size and speed. It also has a method to get their position.

### Car
Inherits from the Vehicle class and moves from left to right across the road.

### Truck
Inherits from the Vehicle class and moves from right to left across the road at a slower speed.

## Object-Oriented Programming Principles:

### Encapsulation

Encapsulation is used in the Player class by making the score and lives private attributes. Methods are used to access and change these values.

### Inheritance

Inheritance is used when the Car and Truck classes inherit attributes and methods from the Vehicle class. This helps avoid repeating code.

### Polymorphism

Polymorphism is used in the move() method. Both the Car and Truck classes have the same method name, but cars move to the right and trucks move to the left.

### Abstraction

Abstraction is used in the Vehicle class with ABC and @abstractmethod. The Vehicle class requires its child classes to have a move() method, but each child class decides how it moves.

## GitHub Repository:

https://github.com/kahmed75/comp120_assignment3

## Python Libraries Used:

- **tkinter:** Used to create the graphical interface, draw game objects and handle keyboard controls.
- **abc:** Used to implement an abstract class and abstract method.

## Group Member Contributions:

This project was completed individually. I was responsible for planning the game, implementing the gameplay, organizing the Python files, implementing the four OOP principles, testing and debugging the game, and preparing the project documentation.
