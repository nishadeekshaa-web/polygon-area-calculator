import math
class Shape:
    """Base class for all shapes."""
    def calculate_area(self):
        """Method for calculating area."""
        pass#
class Rectangle(Shape):
    def __init__(self,width,height):
        self.width=width
        self.height=height
    def calculate_area(self):
        return self.width*self.height#
class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    def calculate_area(self):
        return math.pi*(self.radius**2)
Shapes=[
    Rectangle(10,5),
    Circle(7)
]
for shape in Shapes:
    print(f"Area:{shape.calculate_area():.2f}")