import pytest
import source.shapes as shapes

@pytest.mark.parametrize("side_length, expected_area", [
    (2, 4),      # A square with side length 2 should have an area of 4
    (3, 9),      # A square with side length 3 should have an area of 9
    (4, 16),     # A square with side length 4 should have an area of 16
    (5, 25)])  # A square with side length 5 should have an area of 25
def test_multiple_square_areas(side_length, expected_area):
    square = shapes.Square(side_length)
    assert square.area() == expected_area