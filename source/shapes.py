import math

# The Shape class serves as a base class for different geometric shapes. It defines common attributes and methods that can be inherited by specific shape classes like Circle and Rectangle. The __init__ method initializes the shape with a name, and the area and perimeter methods are defined as placeholders to be implemented by subclasses.
class Shape:

    # The Shape class serves as a base class for different geometric shapes. It defines common attributes and methods that can be inherited by specific shape classes like Circle and Rectangle. The __init__ method initializes the shape with a name, and the area and perimeter methods are defined as placeholders to be implemented by subclasses.
    def __init__(self, name):
        self.name = name

    def area(self):
        pass

    def perimeter(self):
        pass

# The Circle class inherits from the Shape class and represents a circle shape. It has an __init__ method that initializes the circle with a specified radius and sets the name of the shape to "Circle". The area method calculates the area of the circle using the formula π * radius^2, and the perimeter method calculates the circumference using the formula 2 * π * radius.
class Circle(Shape):

    # The __init__ method initializes a Circle object with a specified radius. It calls the superclass constructor to set the name of the shape to "Circle" and assigns the radius attribute based on the provided argument.
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius

# The Rectangle class inherits from the Shape class and represents a rectangle shape. It has an __init__ method that initializes the rectangle with specified width and height and sets the name of the shape to "Rectangle". The area method calculates the area of the rectangle using the formula width * height, and the perimeter method calculates the perimeter using the formula 2 * (width + height).
class Rectangle(Shape):

    # The __init__ method initializes a Rectangle object with a specified width and height. It calls the superclass constructor to set the name of the shape to "Rectangle" and assigns the width and height attributes based on the provided arguments.
    def __init__(self, width, height):
        super().__init__("Rectangle")
        self.width = width
        self.height = height

    # The __eq__ method is defined to compare two Rectangle objects for equality. It checks if the other object is an instance of Rectangle and compares their width and height attributes. If both attributes are equal, it returns True; otherwise, it returns False.
    def __eq__(self, other):
        if not isinstance(other, Rectangle):
            return False
        return self.width == other.width and self.height == other.height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

class Square(Rectangle):

    # The __init__ method initializes a Square object with a specified side length. It calls the superclass constructor to set both the width and height attributes to the same value, effectively creating a square shape.
    def __init__(self, side_length):
        super().__init__(side_length, side_length)