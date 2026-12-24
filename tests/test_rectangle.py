import pytest
import source.shapes as shapes
import math

def test_area():
    rectangle = shapes.Rectangle(4, 5)  # Create a rectangle with width 4 and height 5
    assert rectangle.area() == 20        # Check if the area is calculated correctly

def test_perimeter():
    rectangle = shapes.Rectangle(4, 5)  # Create a rectangle with width 4 and height 5
    assert rectangle.perimeter() == 18   # Check if the perimeter is calculated correctly