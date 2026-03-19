class Robot:
    """
    A class to represent a robot, demonstrating OOP principles.
    """
    # Class attribute (shared by all instances)
    species = "android"

    def __init__(self, name, model):
        """
        Constructor method to initialize object attributes.
        """
        # Instance attributes (unique to each object)
        self.name = name
        self.model = model
        self._power_level = 100 # Encapsulated attribute (private-like)

    def introduce(self):
        """
        A method (behavior) for the robot to introduce itself.
        """
        print(f"Hello, my name is {self.name}.")
        print(f"I am a {self.model} model {self.species}.")
        print(f"My current power level is {self._power_level}%.")

    def charge(self, duration):
        """
        A method to modify an encapsulated attribute with validation.
        """
        self._power_level += duration * 10
        if self._power_level > 100:
            self._power_level = 100
        print(f"{self.name} charged for {duration} hours. Power level: {self._power_level}%.")

    def __str__(self):
        """
        Polymorphism: Provides a string representation of the object.
        """
        return f"Robot Name: {self.name}, Model: {self.model}"

# Create instances (objects) of the Robot class
robot1 = Robot("Robo-One", "RT-4000")
robot2 = Robot("C-3PO", "Protocol Droid")

# Call methods on the objects
print(f"Robot 1 details: {robot1}")
robot1.introduce()
robot1.charge(2)

print(f"\nRobot 2 details: {robot2}")
robot2.introduce()