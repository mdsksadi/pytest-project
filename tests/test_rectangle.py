import pytest
import source.shapes as shapes
import math

@pytest.fixture         # This decorator marks the function as a fixture, which can be used to provide a fixed baseline for tests. Fixtures are used to set up any state or context needed for the tests.
def my_rectangle():
    return shapes.Rectangle(4, 5)  # Create a rectangle with width 4 and height 5

@pytest.fixture
def weird_rectangle():
    return shapes.Rectangle(5, 6)  # Create a rectangle with width 5 and height 6

def test_area(my_rectangle):
    assert my_rectangle.area() == 20        # Check if the area is calculated correctly

def test_perimeter(my_rectangle):
    assert my_rectangle.perimeter() == 18      # Check if the perimeter is calculated correctly

def test_not_equal(my_rectangle, weird_rectangle):
    assert my_rectangle != weird_rectangle      # Check if the two rectangles are not equal