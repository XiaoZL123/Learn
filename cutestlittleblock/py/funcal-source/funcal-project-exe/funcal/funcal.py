#=========funcal=========#
"""
Solve the given issue and return a int/float/str answer rest with the given precision and form.\

The issue includes junior functions in the range of complex numbers.

The answer can be high-precision.

The default setting is a decimal three digit behind dot.
"""
from . import calculation as c
from . import stack as s
from . import transformer as t

#---defblock---#

def cal(issue, precision: int = 3, fraction: bool = False) -> "int | float | complex | str":
    """Accept a given string issue and return the result of the issue in string format."""
    t.set_precision(precision)
    # set precision.
    evaluation = t.token.findall(issue)
    result = s.stack(evaluation)
    # push in the stack of calculation and get the result.
    if fraction:
    # transform the result to fraction if user wants.
        if isinstance(result, tuple):
            raise ValueError("The complex can`t be transformed to fraction.")

        if isinstance(result, list):
            return (f"{result[0]}/{result[1]}")

        answer = c.basic( t.transstr(result), "÷", "1" )
        return (f"{answer[0]}/{answer[1]}")
        # transform the result by using c.basic->c.reduce.
    answer = t.transstr( c.basic(result, "//", None) ) if isinstance(result, list) else t.transstr(result)
    # Remove the fraction.
    return answer
    # Return number answer