import pytest
import source.shapes as shapes
import math

class TestCircle:

    def setup_method(self, method):         # This method is called before each test method is executed. It sets up the necessary environment for the tests.
        print(f"Setting up for {method}")
        self.circle = shapes.Circle(5)      # Create a circle with radius 5

    def teardown_method(self, method):
        print(f"Tearing down after {method}")
        del self.circle     # Clean up the circle instance after each test. It is not necessary here, but for more complex objects, it can be useful to free resources.

    def test_area(self):
        assert self.circle.area() == math.pi * self.circle.radius ** 2      # Check if the area is calculated correctly

    def test_perimeter(self):
        assert self.circle.perimeter() == 2 * math.pi * self.circle.radius  # Check if the perimeter is calculated correctly

    def test_not_same_area_rectangle(self, my_rectangle):
        assert self.circle.area() != my_rectangle.area()      # Check if the area of the circle is not equal to the area of the rectangle