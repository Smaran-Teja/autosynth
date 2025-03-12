from synth.lib.synth import synth, synth_start, specifies
from hypothesis import given, strategies as st

@synth()
def gcd(n1, n2):
    """
    Purpose: finds the greatest common divisor of the 2 given numbers

    >>> gcd(15, 15)
    15
    >>> gcd(-45, -15)
    15
    >>> gcd(-13, 39)
    13
    >>> gcd(15, 25)
    5

    """


@specifies("gcd")
@given(st.integers(max_value=100), st.integers(max_value=100))
def gcd_prop(n1, n2):
    def isGCD():
        maybe_gcd = gcd(n1, n2)
        if(n1 == 0):
            return maybe_gcd == abs(n2)
        
        if(n2 == 0):
            return maybe_gcd == abs(n1)
        
        if (n1 % maybe_gcd == 0 and n2 % maybe_gcd == 0):

            for i in range(maybe_gcd + 1, min(n1, n2)):
                if (n1 % i == 0 and n2 % i == 0):
                    return False
                
            return True
    assert isGCD(), f"{gcd(n1,n2)} is the output, and doesn't satisfy invariant"

            

    
synth_start(globals())