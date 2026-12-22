#=========calculation=========#
"""
Making high precision calculation basic on string.

<str> means origin values;<int> means zoomed values.

<list> means fraction:[x,y] means x/y;<tuple> means complex:(x,y) means x+yi.

The parameter and returned values both are zoomed values.

All the block functions are called in the file,so the parameter of them shouldn`t be zoomed.
"""

from . import transformer as t

class CalculateError(Exception):pass

zoom = None
block_set = {"reduce","arg","ipow","exp","arctan","arth","ln"}

#---defblock---#

def Zoom(calfunc:  "str | int | list | tuple") -> "int | list | tuple":
    """Give the zoomed parameter to functions."""
    def wrapper(*args):
        """Preceding parameters are numbers,the last is operator."""
        global zoom
        zoom = 10 ** t.P
        cal = []

        if calfunc.__name__ in block_set: 
            return calfunc(*args)
        # The block functions needn`t zoomed parameters.
        for p in args:
            if isinstance(p, tuple) and p[1] == 0:
                p = p[0]
            # Cut the image part if it`s zero.
            cal.append(p if isinstance(p, int) else t.transint(p))
        # The normal functions need zoomed parameters.
        return calfunc(*cal)

    return wrapper

#---defblock---#

@Zoom
def basic(
          x: "str | int | list | tuple",
          o: str,
          y: "str | int | list | tuple"
          ) -> "int | list | tuple":
    """Solve the plus,minus,times,quotient and plug the exponent and logarithm."""

    evaluation = {
                "+": lambda x, y: x + y, "-": lambda x, y: x - y,
                "*": lambda x, y: x * y // zoom, "@": lambda x, y: x * y,
                "/": lambda x, y: reduce([x, y]), "//": lambda x, y: (x * zoom) // y, "%": lambda x, y: x % y,
                "^": lambda x, y: exponent(x, y), "~": lambda x, y: (ln(y) * zoom) // ln(x)
                  }

    if isinstance(x, tuple) or isinstance(y, tuple):
    # Solve the complex issue.
        if isinstance(x, list):
            x = (basic(x, "//", None), 0)
        if isinstance(y, list):
            y = (basic(y, "//", None), 0)
        # Reduce the fraction to make easy to solve the complex issue.
        x = x if isinstance(x, tuple) else (x, 0)
        y = y if isinstance(y, tuple) else (y, 0)
        # Transform the parameter into complex number if it isn`t.
        xr, xi = x
        yr, yi = y
        # Extract the real and imaginary parts.
        if o in ("+", "-"):
            return ( evaluation[o](xr, yr), evaluation[o](xi, yi) )
        # x=xr+xi*i; y=yr+yi*i; x+y=(xr+yr)+(xi+yi)*i; x-y=(xr-yr)+(xi-yi)*i
        if o in ("*", "@"):
            return (
                    evaluation[o](xr, yr) - evaluation[o](xi, yi), 
                    evaluation[o](xr, yi) + evaluation[o](xi, yr) 
                    )
        # x=xr+xi*i; y=yr+yi*i; x*y=(xr*yr-xi*yi)+(xr*yi+xi*yr)*i
        if o == "/":
            return (
                    evaluation["//"]( ( (xr * yr) + (xi * yi) ), ( (yi * yi) + (yr * yr) ) ),
                    evaluation["//"]( ( (xi * yr) - (xr * yi) ), ( (yi * yi) + (yr * yr) ) )
                    )
        # x=xr+xi*i; y=yr+yi*i; x/y=((xr*yr+xi*yi)/(yi^2+yr^2))+((xi*yr-xr*yi)/(yi^2+yr^2))*i
        if o == "^":
            return exponent(x, y)
        # Plug exponent function.
        if o == "~":
            return basic( ln(y), "//", ln(x) )
        # Plug logarithm function.
        if o in ("//", "%"):
            raise CalculateError(
                                 "Complex numbers are indivisible." 
                                 if o == "//" else 
                                 "Complex numbers aren`t support to be modulated."
                                 )

    if isinstance(x, list) or isinstance(y, list):
    # Sovle the fraction issue.
        x = x if isinstance(x, list) else [x, zoom]
        y = y if isinstance(y, list) else [y, zoom]
        # Transform the parameter into fraction if it isn`t.
        sorx, dendx = x
        sory, dendy = y
        # Extract the divisor and dividend of the fraction.
        if o in ("+", "-"):
            return reduce( [ basic(sorx * dendy, o, sory * dendx), (dendx * dendy) ] )
        # x=sorx/dendx; y=sory/dendy
        # x+y=(sorx*dendy+sory*dendx)/(dendx*dendy); x-y=(sorx*dendy-sory*dendx)/(dendx*dendy)
        if o in ("*", "@"):
            return reduce( [ (sorx * sory), (dendx * dendy) ] )
        # x=sorx/dendx; y=sory/dendy; x*y=(sorx*sory)/(dendx*dendy)
        if o == "/":
            return reduce( [ (sorx * dendy), (dendx * sory) ] )
        # x=sorx/dendx; y=sory/dendy; x/y=(sorx*dendy)/(dendx*sory)
        if o == "^":
            return reduce( [ exponent(sorx,y), exponent(dendx,y) ] )
        # Plug exponent function.
        if o == "~":
            return basic( [ ( ln(sory) - ln(dendy) ), "//", ( ln(sorx) - ln(dendx) ) ] )
        # x=sorx/dendx; y=sory/dendy; x~y=logx(y)=ln(y)/ln(x)=(ln(sory)-ln(dendy))/(ln(sorx)-ln(dendx))
        if o == "//":
            return (x[0] * zoom) // x[1]
        # Reduce the fraction
        if o == "%":
            return basic(x, "//", None) % basic(y, "//", None)
        # Reduce the fraction and process modulate.
    else:
        return evaluation[o](x, y)
    # Solve the real numbers issue.

#---defblock---#

@Zoom
def reduce(x: "int | list | tuple") -> "int | list | tuple":
    """
    Block function

    Use to reduce the fraction into a zoomed int.
    """
    if not isinstance(x, list):
        x = [x, zoom]
    # Transform the parameter into fraction if it isn`t.
    sor, dend = x; gcd = 1
    # Extract the divisor and dividend of the fraction and get the gcd.
    if isinstance(sor, tuple) or isinstance(dend, tuple):
        return basic(sor, "/", dend)
    # Return parameter if it`s complex number.
    if dend < 0:
        sor, dend = -sor, -dend
    # Make the dividend always positive.
    if dend == 0:
        raise ZeroDivisionError
    # Raise error.
    p, q = absolute(sor), absolute(dend)
    # Make the divisor and dividend all positive to get the gcd easily.
    while q != 0: 
        p, q = q, (p % q)
    gcd = p
    x = [ (sor // gcd), (dend // gcd) ]
    # Reduce.
    return x

#---defblock---#

@Zoom
def arg(z: "str | int | list | tuple") -> int:
    """
    Block function

    Use to get the argument of the complex number.
    """
    r, i = z
    # Extract the real part and imaginary part.
    if r == 0:
        return ( (pi() // 2) if i > 0 else (-pi() // 2) )
    # arg(0+yi)=±pi/2
    if r > 0:
        return arctan( (i * zoom) // r )
    # arg(x+yi)=arctan(y/x), it`s a simple conclusion if we put the complex number into the complex plane.
    else:
        return ( (pi() + arctan( (i * zoom) // r ) ) if i >= 0 else ( -pi() + arctan( (i * zoom) // r ) ) )
    # Argument regression in II, III quadrant: II: pi-|arctan(i/r)|, III: -pi+|arctan(i/r)|.

#---defblock---#

@Zoom
def ipow(x: "str | int | list | tuple", y: int) -> "int | tuple":
    """
    Block function

    Use to solve the integer exponential of exponent issue.
    """
    if y < 0:
        return ( (zoom * zoom) // ipow(x,-y) )
    # Solve the negative exponent: x^-y=1/x^y;
    xy = zoom
    while y:
        if y & 1:
            xy = (xy * x) // zoom
        x = (x * x) // zoom; y >>= 1
    # Fast power algorithm: x^y=x^(y/2)*x^(y/2) if y is even; x^y=x*x^(y-1) if y is odd.
    return xy

#---defblock---#

@Zoom
def exp(x: "str | int | list | tuple") -> "int | tuple":
    """
    Block function

    Use to solve the natural exponent of exponent issue,also can solve the exponent issue except for ipow issue.
    """
    if isinstance(x, list):
        x = basic(x, "//", None)
    # Remove the fraction.
    Rn = ( 10 ** (t.P - t.precision - 3) )
    # Get the minimum value of the last term of the Taylor series.
    if not isinstance(x, tuple):
    # Solve the real number issue.
        n = 0; T = zoom; expx = zoom
        # Get the term time, first term and the sum of the Taylor series.
        I = x // zoom; D = x % zoom
        # Get the integer part and decimal part of the parameter.
        while T >= Rn:
            if x == zoom: D = zoom
            # Get e.
            n += 1
            T = (T * D) // (zoom * n)
            expx += T
            # First term has been zoomed so latter terms shouldn`t be zoomed
            # T{n}=x^n/n!; Tn=T{n-1}*x/n--ZOOM-->Tn=T{n-1}*x//(zoom*n)
        return ( (ipow(e(), I) * expx) // zoom if x != zoom else expx )
    else:
    # Solve the complex number issue.
        z = x; r, i = z
        # Get the real part and imaginary part of the complex number.
        if i == 0:
            return exp(r)
        # Return the exp(r) if z is a real number to avoid the endless circulation.
        I = r // zoom; D = r % zoom
        # Get the integer part and decimal part and use ipow to solve the integer part.
        i %= (2 * pi()); z = (D, i)
        # Replace the decimal part to real part, so that r<1, converge the imaginary part, so that i<2pi.
        # So that we can improve the speed and precision of the Taylor series.
        n = 0; T = (zoom, 0); expz = (zoom, 0)
        # Get the term time, first term and the sum of the Taylor series.
        while (T[0] * T[0]) + (T[1] * T[1]) >= (Rn*Rn):
        # Taylor series: make sure the modulus`s square of the last term >= Rn`s square.  
            n += 1
            T = basic( T, "*", basic( z, "/", (zoom * n) ) )
            expz = basic(expz, "+", T)
        
        expz = basic(ipow(e(), I), "*", expz)
        # Return the answer: e^z=e^I*e^D.
        return expz

#---defblock---#

@Zoom
def arctan(x: "str | int | list | tuple") -> "int | tuple":
    """
    Block function

    Use to solve the arctangent issue.
    """
    if isinstance(x, list):
        x = basic(x, "//", None)
    # Remove the fraction.
    Rn = ( 10 ** (t.P - t.precision - 3) )
    # Get the minimum value of the last term of the Taylor series.
    n = 0; T = x; atanx = x
    # Get the term time, first term and the sum of the Taylor series.
    if not isinstance(x, tuple):
    # Solve the real number issue.
        if abs(x) == zoom:
            return ( (pi() // 4) if x > 0 else (-pi() // 4) )
        # arctan(1)=±pi/4 when x=1.
        if abs(x) > zoom:
            return (
                    ( pi() // ( 2 - arctan( (zoom * zoom) // x ) ) ) 
                    if x > 0 else 
                    ( -pi() // ( 2 - arctan( (zoom * zoom ) // x ) ) )
                    )
        # Use atan(x)=±pi/2-atan(1/x) when |x|>1, can avoid large number(almost 10^(p+3) terms) of iterations.
        while T >= Rn or T <= -Rn:
        # Taylor series: make sure the modulus`s absolute value of the last term >= Rn`s absolute value.
            n += 1
            T =- ( ( T * x * x * (2 * n - 1) ) // ( zoom * zoom * (2 * n + 1) ) )
            atanx += T
            # T{n}=(-1)^n*x^(2n+1)/(2n+1).
            # T{n}=-T{n-1}*x^2*(2n-1)/(2n+1)--ZOOM-->T{n}=-T{n-1}*x*x*(2n-1)//(zoom*zoom*(2n+1))
            # The first term has been zoomed so latter terms shouldn`t be zoomed.
        return atanx

    else:
    # Solve the complex number issue.
        z = x; r, i = z
        # Get the real part and imaginary part of the complex number.
        if r == 0 and absolute(i) == zoom:
            raise CalculateError("The function of arctan is undefined at ±i, tending to ±∞.")
        r, i = arth( (-i, r) )
        # arctan(z)=arth(iz)/i=-i*arth(iz).
        return (i,-r)
  
#---defblock---#

@Zoom
def arth(x: "str | int | list | tuple") -> "int | tuple":
    """
    Block function

    Use to solve the inverse hyperbolic tangent issue.
    """
    if isinstance(x, list):
        x = basic(x, "//", None)
    # Remove the fraction.
    Rn = ( 10 ** (t.P - t.precision - 3) )
    # Get the minimum value of the last term of the Taylor series.
    n = 0; T = x; arthx = x
    # Get the term time, first term and the sum of the Taylor series.
    if not isinstance(x, tuple):
    # Solve the real number issue.
        if absolute(x) <= zoom:
        # Converge the parameter in [0,1].
            if absolute(x) == zoom:
                raise CalculateError("The function of arth is undefined at ±1, tending to ±∞.")

            while T >= Rn or T <= -Rn:
                n += 1
                T = ( T * x * x * (2 * n - 1) ) // ( zoom * zoom * (2 * n + 1) )
                arthx += T
                # T{n}=x^(2n+1)/(2n+1).
                # T{n}=T{n-1}*x^2*(2n-1)/(2n+1)--ZOOM-->T{n}=T{n-1}*x*x*(2n-1)//(zoom*zoom*(2n+1)).
                # The first term has been zoomed so latter terms shouldn`t be zoomed.
        else:
            arthx = basic( basic( ln(zoom + x), "-", ln(zoom - x) ), "/", 2 * zoom )
        # Solve the complex number result but define in the real number region.
        # Moubius transformation: arthx=0.5ln((1+x)/(1-x))=0.5(ln(1+x)-ln(1-x))=0.5(ln(zoom+x)-ln(zoom-x)).
        return arthx

    else:
    # Solve the complex number issue.
        z = x
        arthz = basic(
                      basic(
                            ln( basic(zoom, "+", z) ), "-", ln( basic(zoom, "-", z) )
                            ),
                      "/",
                      (2 * zoom)
                      )
        #Moubius transformation: arthz=0.5ln((1+z)/(1-z))=0.5(ln(1+z)-ln(1-z))=0.5(ln(zoom+z)-ln(zoom-z)).
        return arthz

#---defblock---#

@Zoom
def ln(x: "str | int | list | tuple") -> "int | tuple":
    """
    Block function

    Use to solve the natural logarithm issue.
    """
    if isinstance(x, list):
        x = basic(x, "//", None)
    # Remove the fraction.
    if x == (2 * 10 ** t.P):
        return ( 2 * arth( [1, 3] ) )
    # Get the ln2
    lnx = None; k = 0
    # Get the term time, first term and the sum of the Taylor series.
    if isinstance(x,tuple):
    # Solve the complex number issue.
        z = x; r, i = z
        # Get the real part and imaginary part of the complex number.
        return ( ln( ( (r * r) + (i * i) ) // zoom) // 2, arg(z) )
        #lnz=ln(r*e^iθ)=ln(|z|*e^(iarg(z)))=ln(|z|)+iarg(z)=0.5ln(r^2+i^2)+iarg(z)=(0.5ln((r*r+i*i)//zoom),arg(z)).
    else:
    # Solve the real number issue.
        if x == 0:
            raise CalculateError("The function of ln is undefined at 0, tending to -∞.")
        if 0 < x < zoom: 
            lnx =- ln( (zoom * zoom) // x )
        # Converge ln(x)=-ln(1/x) when 0<x<1, so that we can avoid large number of iterations.
        if x < 0:
            return ( ln(-x), pi() )
        # Solve the complex number result but define in the real number region.
        # ln(x)=ln(-x*e^(iπ))=ln(-x)+iπ.
        else:
        # Moubius transformation.
            while x > (2 * zoom):
                x //= 2; k += 1
            # Use ln(x)=ln(x/2)+ln(2) to converge the parameter in [1,2].
            lnx = ( ln2() * k + arth( ( (x - zoom) * zoom ) // (x + zoom) ) * 2 )
            # lnx=2*arth((x-1)/(x+1)).
            return lnx

#---defblock---#

@Zoom
def exponent(
             x: "str | int | list | tuple",
             y: "str | int | list | tuple"
             ) -> "int | tuple":
    """Solve the exponent issue"""
    if isinstance(x, tuple) or isinstance(y, tuple):
        return exp( basic( y, "*", ln(x) ) )
    # Solve the complex number exponent issue: x^y=e^(y*ln(x)).
    else:
    # Solve the real number exponent issue.
        if x == 0:
        # Solve the zero exponent issue.
            y = basic(y, "//", None) if isinstance(y, list) else y
            # Remove the fraction.
            if y < 0:
                raise CalculateError("The negative exponent of 0 is undefined, tending to ∞.")
            # 0^(-C^2)→∞.
            else:
                return zoom if y == 0 else 0
            #0^0=1; 0^(C^2)=0.
        if x == zoom:
            return zoom
        # 1^C=1.
        if isinstance(y, list):
        # Solve the fraction exponent issue.
            sor, dend = y; d = basic(y, "//", None)
            # Get the divisor and dividend and the decimal after reducing of the fraction.
            I = d // zoom; D = d % zoom
            # Get the integer part and decimal part of the exponent after reducing.
            A = basic( ipow(x, I), "*", exp( basic(D, "*", ln(x) ) ) )
            # Get the answer: x^y=x^(I+D)=x^I*x^D=e^(D*ln(x))*x^I
            if x > 0:
                return A
            # If the base is positive, we just return it`s answer.
            else:
            # If the base is negative, we need to judge the form of the answer.
                if dend % 2:
                    return -absolute(A) if sor % 2 else absolute(A)
                # If the dividend is odd, the answer can be a real number, so we return the modulus of the answer.
                # If the divisor is odd, the answer will be negative, instead it will be positive.
                else:
                    return A
                # If the dividend is even, the answer will be a complex number, so we return the answer.
        else:
        # Solve the non-fractional exponent issue.
            if y % zoom == 0:
                return ipow( x, (y // zoom) )
            # If the exponent is an integer, we use ipow function to solve it.
            else:
            # If the exponent is a decimal, we use the exp function to solve it.
                I = y // zoom
                D = y % zoom
                # Get the integer and decimal parts of the exponent.
                return basic( ipow(x, I), "*", exp( basic(D, "*", ln(x) ) ) )

#---defblock---#

@Zoom
def absolute(x: "str | int | list | tuple") -> "int | list":
    """Use to get the absolute value or modulus of the number."""
    if isinstance(x, list):
        x[0] = x[0] if x[0] >= 0 else -x[0]
        x[1] = x[1] if x[1] >= 0 else -x[1]
        return x
    # Solve the absolute value of a fraction.
    if isinstance(x, tuple):
        return exponent( ( ( (x[0] * x[0]) + (x[1] * x[1]) ) // zoom ), (zoom // 2) )
    # Solve the modulus of a complex number: (xr^2+xi^2)^(1/2).
    return (x if x >= 0 else -x)
    # Solve the absolute value of a real number.

#---defblock---#

@Zoom
def gamma(x: "str | int | list | tuple", o: str) -> "int | tuple":
    """Use to solve the gamma function, factorial, double-factorial issue."""
    if isinstance(x, list):
        x = basic(x, "//", None)
    # Remove the fraction.
    if o == "!!":
    # Solve the double-factorial issue.
        try:
            if x % zoom or x < 0:
                raise ValueError

            x //= zoom;y = x
            # Get the first term and remove the zoom of the parameter to avoid the accumulating of zoom.
            if x == 0 or x == 1:
                return zoom
            # 0!!=1; 1!!=1
        except (ValueError, TypeError):
            raise CalculateError("Double factorial is only defined for non-negative integers.")

        for n in range( (x - 2), 1, -2 ):
            y *= n

        return (y*zoom)

    if o == "!":
    # Sovle the factorial issue.
        try:
        # Solve the integer factorial issue.
            if x % zoom or x < 0:
                raise ValueError
            # Give the negative integer and decimal to the gamma function.
            x //= zoom; y = x
            # Get the first term and remove the zoom of the parameter to avoid the accumulating of zoom
            if x == 0 or x == 1:
                return zoom
            # 0!=1; 1!=1
            for n in range( (x - 1), 1, -1 ):
                y *= n

            return (y * zoom)

        except (ValueError, TypeError):
        # Solve the gamma function.
            gammaz = None
            # Γ(z+1)=(z)!, we use gamma(z) to represent (z)!
            if isinstance(x, list):
                x = basic(x, "//", None)
            # Remove the fraction.
            r, i = ( x if isinstance(x, tuple) else (x, 0) )
            # Extract the real part and imaginary part.
            if i == 0 and r % zoom == 0 and r < 0:
                raise CalculateError("The function of gamma is undefined at negative integers, tending to ∞.")
            N = max(10, int( (t.precision + 3) / 2.73 ) + 1)
            # The gamma function is only accurate for large numbers.
            # So we use a lager number: N (using Γ((z+1)+N to solve gamma(z)) to zoom smaller parameter.
            # N is decided to precision, N=(p+3)/(2pi/ln10)≈(p+3)/2.73, and N>=10.
            stirling = max(0, ( ( (N * zoom) - r ) // zoom ) )
            # Use Stirling formula to approximate the gamma function: Γ(z+1)≈sqrt(2πz)(z/e)^z.
            bernoulli = B2( int( 3.14 * N ) )
            # Get the Bernoulli numbers to improve the precision of Stirling formula.
            Z=( ( r + ( (stirling + 1 ) * zoom ) ), i )
            # To solve gamma(z) directly is not easy
            # So we use Γ(z+(Stirling+1))=gamma(Z) to solve it approximately.
            LnZ=basic(
                      basic(
                            basic(
                                  basic( Z , "-" , (zoom//2) ), 
                                  "*",
                                  ln(Z) 
                                  ),
                            "-",
                            Z
                            ),
                      "+",
                      ( ( ln2() + ln( pi() ) ) //2 )
                      )
            # We use LnZ to represent ln(gamma(Z))=ln(Z!).
            w = Z; squaZ = basic(Z, "*", Z)

            for k, b in enumerate(bernoulli):
            # Get the Bernoulli numbers.
                if k == 0:
                    continue
                # Skip the first term of the Bernoulli numbers.
                Bn = basic( basic( b, "/", [ ( (2 * k) * (2 * k - 1) ), 1 ] ), "/", w )
                LnZ = basic(LnZ, "+", Bn)
                w = basic(w, "*", squaZ)
            # Bn=∑(B/Z^(2k+1)),k=0→n.
            # LnZ=(Z-1/2)ln(Z)-Z+ln(2pi)/2+Bn.
            gammaz = exp(LnZ)
            for n in range(stirling, 0, -1):
                gammaz = basic( gammaz, "/", ( ( r + (n * zoom) ), i ) )
            # gamma(z)=gamma(Z)/Stirling!=gamma(Z)/Striling/Striling-1/...=Γ(z+1).
            # When Stirling=0, gamma(Z)=gamma(z).
            return (gammaz if isinstance(x, tuple) or isinstance(x, int) else gammaz[0])
            # Give complex number answer when parameter is complex number
            # Give real number answer when parameter is real number.

#---defblock---#

@Zoom
def logarithm(o: str, x: "str | int | list | tuple") -> "int | list | tuple":
    """Use to solve the logarithm issue,including natural logarithm and common logarithm."""
    if isinstance(x, list):
        x = basic(x, "//", None)
    # Remove the fraction.
    lnx = ln(x)
    # Get the natural logarithm of the parameter.
    evaluation={
                "ln": lambda: lnx,
                "lg": lambda: basic( lnx, "/", ln10() ),
                }
    # lgx=lnx/ln10.
    return evaluation[o]()

#---defblock---#

@Zoom
def trigonometric(o: str,x: "str | int | list | tuple") -> "int | list | tuple":
    """Use to solve the trigonometric issue."""
    if isinstance(x, list):
        x = basic(x, "//", None)
    # Remove the fraction.
    sinx = None; cosx = None; sinz = None; cosz = None

    if not isinstance(x, tuple):
    # Solve the real number issue.
        tri = exp( (0, x) )
        sinx = tri[1]; cosx = tri[0]
        # We use e^(ix)=cosx+isinx to get the sinx and cosx.
    else:
    # Solve the complex number issue.
        z = x; r, i = z
        sinz = basic( basic( exp( (-i, r) ), "-", exp( (i, -r) ) ), "/", ( 0, (2 * zoom) ) )
        cosz = basic( basic( exp( (-i, r) ), "+", exp( (i, -r) ) ), "/", ( 0, (2 * zoom) ) )
        # Use the rotation in the complex plane to solve the issue.
        # sinz=(e^(-iz)-e^(iz))/(2i); cosz=(e^(-iz)+e^(iz))/2; z*i=(r,i)*i=(-i,r).
    evaluation={
                "sin": lambda: sinx if sinx != None else sinz,
                "cos": lambda: cosx if cosx != None else cosz,
                "tan": lambda: basic(sinx, "/", cosx) if sinx != None else basic(sinz, "/", cosz),
                "cot": lambda: basic(cosx, "/", sinx) if cosx != None else basic(cosz, "/", sinz),
                "sec": lambda: basic(zoom, "/", cosx) if cosx != None else basic(zoom, "/", cosz),
                "csc": lambda: basic(zoom, "/", sinx) if sinx != None else basic(zoom, "/", sinz)
                }
    
    return evaluation[o]()

#---defblock---#

@Zoom
def hyperbolic(o: str, x: "str | int | list | tuple") -> "int | list | tuple":
    """Use to solve the hyperbolic issue."""
    if isinstance(x, list):
        x = basic(x, "//", None)
    # Remove the fraction.
    shx = None; chx = None; shz = None; chz = None

    if not isinstance(x, tuple):
        shx = ( exp(x) - exp(-x) ) // 2; chx = ( exp(x) + exp(-x) ) // 2
    # Solve the real number issue.
    else:
    # Solve the complex number issue.
        shz = basic( basic( exp(x), "-", exp( basic(0, "-", x) ) ), "/", "2" )
        chz = basic( basic( exp(x), "+", exp( basic(0, "-", x) ) ), "/", "2" )

    evaluation={
                "sh": lambda: shx if shx != None else shz, "sinh": lambda: shx if shx != None else shz,
                "ch": lambda: chx if chx != None else chz, "cosh": lambda: chx if chx != None else chz,
                "th": lambda: basic(shx, "/", chx) if shx != None else basic(shz, "/", chz),
                "tanh": lambda: basic(shx, "/", chx) if chx != None else basic(shz, "/", chz)
                }
    
    return evaluation[o]()

#---defblock---#

@Zoom
def antonymous_trigonometric(o: str, x: "str | int | list | tuple") -> "int | tuple":
    """Use to solve the antonymous_trigonometric issue."""
    if isinstance(x, list):
        x = basic(x, "//", None)
    # Remove the fraction.
    if not isinstance(x, tuple):
        if absolute(x) == zoom and o in ("arcsin", "asin"):
            return ( (pi() // 2) if x > 0 else (-pi() // 2) )
        if absolute(x) == zoom and o in ("arccos", "acos"):
            return (0 if x > 0 else pi())
    # arcsin(±1)=±pi/2; arccos(±1)=0,pi
    arcsinx = arctan(
                     basic( x, "/", exp( 
                                     basic(
                                             ln( basic( zoom, "-", basic(x, "*", x) ) ),
                                             "//",
                                             "2"
                                             )
                                     )
                         )
                     )
    # arcsinx=arctan(x/sqrt(1-x^2))=arctan(x/exp(0.5ln(1-x^2)))=arctan(x/exp(0.5ln(zoom-x^2)))
    # arccosx=pi/2-arcsinx
    evaluation={
                "arcsin": lambda: arcsinx, "asin": lambda: arcsinx,
                "arccos": lambda: (pi() // 2) - arcsinx, "acos": lambda: (pi() // 2) - arcsinx,
                "arctan": lambda: arctan(x), "atan": lambda: arctan(x)
                }
    
    return evaluation[o]()

#---defblock---#

@Zoom
def antonymous_hyperbolic(o: str,x: "str | int | list | tuple") -> "int | tuple":
    """Use to solve the antonymous_hyperbolic issue."""
    if isinstance(x, list):
        x = basic(x, "//", None)
    # Remove the fraction.
    evaluation={
                "arsh": lambda: ln( basic( x, "+", basic( basic( basic(x, "*", x), "+", zoom ), "^", [1,2] ) ) ),
                "ash": lambda: ln( basic( x, "+", basic( basic( basic(x, "*", x), "+", zoom ), "^", [1,2] ) ) ),
                "arsinh": lambda: ln( basic( x, "+", basic( basic( basic(x, "*", x), "+", zoom ), "^", [1,2] ) ) ),
                "arch": lambda: ln( basic( x, "+", basic( basic( basic(x, "*", x), "-", zoom ), "^", [1,2] ) ) ),
                "ach": lambda: ln( basic( x, "+", basic( basic( basic(x, "*", x), "-", zoom ), "^", [1,2] ) ) ),
                "arcosh": lambda: ln( basic( x, "+", basic( basic( basic(x, "*", x), "-", zoom ), "^", [1,2] ) ) ),
                "arth": lambda: arth(x), "ath": lambda: arth(x), "artanh": lambda: arth(x)
                }

    return evaluation[o]()

#---defblock---#

Euler = {}; Ludolphine = {}; IIlog = {}; Xlog =  {}
# Constant cache.
def e() -> int:
    if t.P not in Euler:
        Euler[t.P] = exp(10 ** t.P)
    return Euler[t.P]
# Taylor expansion:e=exp(1)=1+1/1!+1/2!+1/3!+...+1/n!+...
def pi() -> int:
    if t.P not in Ludolphine:
        Ludolphine[t.P] = ( 16 * arctan( [1, 5] ) ) - ( 4 * arctan( [1, 239] ) )
    return Ludolphine[t.P]
# Machin's formula:pi=16*arctan(1/5)-4*arctan(1/239).
def ln2() -> int:
    if t.P not in IIlog:
        IIlog[t.P] = ln(2 * 10 ** t.P)
    return IIlog[t.P]
# Moubius transform:lnx=2arth((x-1)/(x+1));ln2=2*arth(1/3).
def ln10() -> int:
    if t.P not in Xlog:
        Xlog[t.P] = ln(10 * 10 ** t.P)
    return Xlog[t.P]
# Moubius transform:lnx=2arth((x-1)/(x+1));ln10=3ln2+ln(5/4)=3ln2+2*arth(1/9).

#---defblock---#

Bernoulli=[ [1, 1] ]
# Bernoulli numbers cache.
def B2(n: int) -> list:
    if n < len(Bernoulli):
        return Bernoulli
    # Cache hit.
    else:
    # Cache miss.
        m = len(Bernoulli)
        for m in range( m, (n + 1) ):
        # add terms.
            sigma = [0, 1]
            # Get the Σ.
            for i in range(1, m):
            # Solve the Σ
                b = Bernoulli[i]; C = 1
                for j in range(2 * i):
                    C = C * ( (2 * m) + 1 - j ) // (j + 1)
                # Solve the combination: C(2m+1,2i).
                sigma = basic( sigma, "+", basic( [C, 1], "*", b) )
            
            B_2m = basic( [1, ( (2 * m) + 1) ], "*", basic( [ (2 * m) - 1, 2 ], "-", sigma ) )
            Bernoulli.append(B_2m)
            # Get the even Bernoulli number: B_2m=[1/(2m+1)][(2m+1)/2-Σi(1→n-1):(C(2m+1,2i)*B_2i)]
        return Bernoulli
# Bernoulli numbers:[B_0,B_2,...,B_2n], B_2n=[1/(2n+1)][(2n+1)/2-Σi(1→n-1):(C(2n+1,2i)*B_2i)]