import pytest

def test_area(my_rectangle):
    assert my_rectangle.area() == 20        # Check if the area is calculated correctly

def test_perimeter(my_rectangle):
    assert my_rectangle.perimeter() == 18      # Check if the perimeter is calculated correctly

def test_not_equal(my_rectangle, weird_rectangle):
    assert my_rectangle != weird_rectangle      # Check if the two rectangles are not equal