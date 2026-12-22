#=========stack=========#
"""
Doing the calculation by the two stack.
"""
from . import calculation as c
from . import transformer as t

class EmptyError(Exception): pass

#---defblock---#

def functpop(o: str, x: "int | list | tuple") -> "int | list | tuple":
    """Pop the operator of function."""
    if o in ("sin", "cos", "tan", "cot", "sec", "csc"):
        return c.trigonometric(o, x)
    # Pop the trigonometric.
    if o in ("arcsin", "asin", "arccos", "acos", "arctan", "atan"):
        return c.antonymous_trigonometric(o, x)
    # Pop the antonymous trigonometric.
    if o in ("ln", "lg"):
        return c.logarithm(o, x)
    # Pop the logarithm.
    if o in ("sh", "sinh", "ch", "cosh", "th", "tanh"):
        return c.hyperbolic(o, x)
    # Pop the hyperbolic.
    if o in ("arsh", "ash", "arsinh", "asinh", "arch", "ach", "arcosh", "acosh", "arth", "ath", "artanh", "atanh"):
        return c.antonymous_hyperbolic(o, x)
    # Pop the antonymous hyperbolic.

#---defblock---#

def stack(put: list) -> "int | list | tuple":
    """Splicing the put at two times and return the result of the issue."""
    num = []; ope = []#double stack
    constent = {"e": c.e(), "π": c.pi(), "pi": c.pi()}
    operator_tuple = ("+", "-", "×", "÷", "//", "%", "@", "^", "~", "!", "!!")
    function_tuple = (
                    "sin", "cos", "tan", "cot", "sec", "csc",#trigonometric
                    "arcsin", "asin", "arccos", "acos", "arctan", "atan",#antonymous trigonometric
                    "ln", "lg", "log",#logarithm
                    "sh", "sinh", "ch", "cosh", "th", "tanh",#hyperbolic
                    "arsh", "ash", "arsinh", "asinh", "arch", "ach", 
                    "arcosh", "acosh", "arth", "ath", "artanh", "atanh"#antonymous hyperbolic
                      )
    brackt_pair = {")": "(", ">": "<"}
    operator_weight = {"+": 1, "-": 1, "×": 2, "÷": 2, "//": 2, "%": 2, "@": 3, "^": 4, "~": 5, "(": 0, "<": 0}

    if not put:
        raise EmptyError("There`s nothing to solve")
    # Check the illegally put.
    for i, p in enumerate(put):
    # Traverse the put.
        if p == "log":
            continue
        # Pass the "log": I add "log" to display in the screen but we needn`t it in our calculating.
        if p in operator_tuple:
        # Push the operator in stack of operator.
            if p not in ("!", "!!"):
            # Push the basic operator.
                if p in ("+", "-") and (i == 0 or put[i-1] in operator_weight or put[i-1] in function_tuple):
                    num.append(1 if p == "+" else -1);ope.append("@")
                # Combine and push + and - by using the operator of @(a directly times without "zoom").
                else:
                # Push other basic operator.
                    while ope and (
                                operator_weight[p] < operator_weight[ope[-1]] if p == "^" 
                                else operator_weight[p] <= operator_weight[ope[-1]]
                                ):
                    # Judge the weight.
                        y = num.pop(); x = num.pop(); o = ope.pop()

                        num.append( c.basic(x,o,y) )
                    # Get higher weight result.
                    ope.append(p)

            else:
                num.append( c.gamma(num.pop(), "!") if p == "!" else c.gamma(num.pop(), "!!") )
            # Push the gamma function.
        elif p in brackt_pair.values():
            ope.append(p)
        # Push the brackets and absolute in stack of operator.
        elif p in brackt_pair:
        # Pop the brackets and absolute in stack of operator.
            while ope[-1] != brackt_pair[p]:
            # Clean brackets.
                y = num.pop(); x = num.pop(); o = ope.pop()

                num.append( c.basic(x,o,y) )
                # Get the result in brackets.
            ope.pop()

            if p == ">":
                num.append( c.absolute( num.pop() ) )
            # Judge the absolute.
            if i < len(put) - 1 and put[i + 1] in (*function_tuple, "(", "<", *constent, "i"):
            # Judge the implicit time.
                while ope and operator_weight["×"] <= operator_weight[ope[-1]]:
                # Judge the weight.
                    y = num.pop(); x = num.pop(); o = ope.pop()

                    num.append( c.basic(x,o,y) )
                    # Get higher weight result.
                ope.append("×")
                # Add the implicit time.
            if ope and ope[-1] in function_tuple:
                num.append( functpop( ope.pop(), num.pop() ) )
            # Get the result of functions.
        elif p in function_tuple:
            ope.append(p)
        # Push the functions in stack of operator.
        else:
        # Push the numbers in stack of number and the angle in stack of operator.
            if p in ("e", "pi", "π", "i"):
                num.append( constent[p] if p != "i" else (0, 10 ** t.P) )
            # Push the e and π,i is pushed by the form of (0,10^P).
            elif p == "°":
                num.append( c.basic( c.basic(num.pop(),"÷","180"), "×", constent["π"]) )
            # Transform the angle into radian.
            else:
                num.append(p)
            # Push the numbers.
            if i < len(put) - 1 and put[i + 1] in (*function_tuple, "(", "<", *constent, "i"):
            # Judge the implicit time.
                while ope and operator_weight["×"] <= operator_weight[ope[-1]]:
                # Judge the weight.
                    y = num.pop(); x = num.pop(); o = ope.pop()

                    num.append( c.basic(x,o,y) )
                    # Get higher weight result.
                ope.append("×")
                # Add the implicit time.
            if ope and ope[-1] in function_tuple:
                num.append( functpop( ope.pop(), num.pop() ) )
            # Get the result of functions.

    while ope:
    # Clean the stacks.
        y = num.pop(); x = num.pop(); o = ope.pop()

        num.append(c.basic(x,o,y))
        # Get the findal result.
    return num[0]