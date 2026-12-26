import pytest
import time
import source.my_functions as my_functions

def test_add():
    result = my_functions.add(1, 4)
    assert result == 5

def test_add_strings():
    result = my_functions.add("Hello, ", "World!")
    assert result == "Hello, World!"

def test_divide():
    result = my_functions.divide(10, 2)
    assert result == 5

def test_divide_by_zero():
    with pytest.raises(ValueError):
        my_functions.divide(10, 0)

@pytest.mark.slow
def test_very_slow():
    time.sleep(5)
    result = my_functions.divide(10, 2)
    assert result == 5

@pytest.mark.skip(reason="Skipping this test for demonstration purposes")
def test_broken_add():
    result = my_functions.add(1, 4)
    assert result == 6  # This assertion is intentionally incorrect to demonstrate a failing test

@pytest.mark.xfail(reason="We know we cannot divide by zero, so we expect this test to fail")
def test_divide_by_zero_xfail():
    result = my_functions.divide(10, 0)
    assert result == 5  # This assertion is intentionally incorrect to demonstrate an expected failure