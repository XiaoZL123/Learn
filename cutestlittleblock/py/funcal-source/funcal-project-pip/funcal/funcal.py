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

def cal(issue, precision: int = 7, fraction: bool = False) -> "int | float | complex | str":
    """
    Accept a given string issue and return the result of the issue in string format.

    Return int or complex if precision=0; Return float or complex if 0<presision<=15; Return str if precision>15

    Return a str like "x/y" if fraction is True
    """
    t.set_precision(precision)
    # set precision.
    if not isinstance(issue, str):
        issue = str(issue)
    # Transform the issue into str.
    evaluation = t.token.findall(issue)

    if "".join(evaluation) != "".join( issue.split() ):
        raise ValueError(f"Unknown character in issue: {issue!r}.")
    # Get the evaluation of the issue and check the illegally issue.
    result = s.stack(evaluation)
    # push in the stack of calculation and get the result.
    if fraction:
    # transform the result to fraction if user wants.
        if isinstance(result, tuple):
            raise ValueError("The complex can`t be transformed to fraction.")


        if isinstance(result, list):
            return (f"{result[0]}/{result[1]}")

        answer = c.basic( t.transstr(result), "/", "1" )
        return (f"{answer[0]}/{answer[1]}")
        # transform the result by using c.basic->c.reduce.
    answer = t.transstr( c.basic(result, "//", None) ) if isinstance(result, list) else t.transstr(result)
    # Remove the fraction.
    if precision == 0:
    # Give the int/complex answer if the precision is 0.
        if isinstance(result, tuple):
            answer = t.transstr(result).replace("i", "j")
            return ( complex(answer) if answer[-1] == "j" else int(answer) )
        # Give the complex/int answer.
        return int(answer)
        # Give the int answer.
    if precision <= 15:
    # Give the float/complex answer if the precision supports.
        if isinstance(result, tuple):
            answer = t.transstr(result).replace("i", "j")
            return ( complex(answer) if answer[-1] == "j" else float(answer) )
        # Give the complex/float answer.
        return float(answer)
        # Give the float answer.

    return answer
    # Give the str answer if precision out of range.