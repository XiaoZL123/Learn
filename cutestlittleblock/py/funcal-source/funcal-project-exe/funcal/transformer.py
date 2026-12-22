#=========transformer=========#
"""
Transforming the values and define precisions.
"""
import re

token = re.compile(
                r"""
                \d+ \.? \d* | e | pi | π | i | ° |#numbers and angle
                \+ | \- | × | ÷ | // | % | \^ | !! | ! |#operators
                \( | \) | < | > |#brackets and absolute
                sin | cos | tan | cot | sec | csc |#trigonometric
                arcsin | asin | arccos | acos | arctan | atan |#antonymous trigonometric
                ln | lg | log | ~ |#logarithm
                sh | sinh | ch | cosh | th | tanh |#hyperbolic
                arsh | ash | arsinh | asinh | arch | ach |
                arcosh | acosh | arth | ath | artanh | atanh #antonymous hyperbolic
                """,
                re.VERBOSE
                )
precision = None;P = None

#---defblock---#

def set_precision(p: int) -> None:
    """Set the precision."""
    global precision,P

    if not isinstance(p, int) or p < 0:
        raise ValueError("Precision must be a natural number.")
    
    precision = p; P = p * 2 + 10

#---defblock---#

def transint(N: "str | int | list | tuple") -> int:
    """transform the parameter into a zoomed value."""
    try: 
        float(N)
    except (ValueError, TypeError): 
        return N
    # Skip the operator and e,pi.
    I, _, D = str(N).partition(".")
    # Cut the dot.
    return int(I + (D + "0" * P)[: P])

#---defblock---#

def transstr(N: "int | list | tuple") -> str:
    """transform the answer into string."""
    # Transform the answer into a string.
    zoom = 10 ** (P - precision)
    # Get the zoom level that user wants.
    if isinstance(N, str): 
        N = transint(N)
    # Transform the single(real numbers but not fraction) answer.
    if isinstance(N,tuple):
    # Transform the complex answer.
        R = transstr(N[0]); I = transstr(N[1])
        # Separate the real part and imaginary part.
        if float(R) and float(I): 
            return (R + (I if I[0] == "-" else "+" + I) + "i")
        # Throw the zore part.
        else:
            return (I + "i" if float(R) == 0 else R)

    if isinstance(N,list):
        return N
    # Transform the fraction answer(just return it).
    A = str( ( ( N if N >= 0 else -N) + zoom // 2) // zoom ).zfill(precision + 1)
    # Splicing and fill the answer.
    A = ( ("-" if N < 0 else "") + A[: -precision] + "." + A[-precision:] )
    # Plug the dot and the sign.
    return (A if precision > 0 else A.replace(".", ""))