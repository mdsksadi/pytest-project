import pytest
from source import shapes

@pytest.fixture         # This decorator marks the function as a fixture, which can be used to provide a fixed baseline for tests. Fixtures are used to set up any state or context needed for the tests.
def my_rectangle():
    return shapes.Rectangle(4, 5)  # Create a rectangle with width 4 and height 5

@pytest.fixture     # This decorator marks the function as a fixture, which can be used to provide a fixed baseline for tests. Fixtures are used to set up any state or context needed for the tests.
def weird_rectangle():
    return shapes.Rectangle(5, 6)  # Create a rectangle with width 5 and height 6