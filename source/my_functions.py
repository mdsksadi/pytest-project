def add (number_one, number_two):
    """This function adds two numbers together."""
    return number_one + number_two

def divide (number_one, number_two):
    """This function divides the first number by the second number."""
    if number_two == 0:
        raise ValueError("Cannot divide by zero.")
    return number_one / number_two