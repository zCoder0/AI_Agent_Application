
def multiply(a: float, b:float) -> float:
    """
    multiply:

    Arguements:

        a -> first float value 
        b -> second float value 
    
        output :
            it returns multiplied float type value eg:21.124
    """
    return a * b 


def addition(a: float, b: float) -> float:
    """
    addition:

    Arguments:

        a -> first float value
        b -> second float value

        output:
            it returns the sum of two float values
    """
    return a + b


def devision(a: float, b: float) -> float:
    """
    devision:

    Arguments:

        a -> first float value
        b -> second float value

        output:
            it returns the division of two float values
    """
    return a / b


def subtraction(a: float, b: float) -> float:
    """
    subtraction:

    Arguments:

        a -> first float value
        b -> second float value

        output:
            it returns the difference of two float values
    """
    return a - b


operator_tools = [multiply, addition, devision, subtraction]