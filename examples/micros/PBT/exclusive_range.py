from synth.lib.synth import synth, synth_start, specifies
from hypothesis import given, strategies as st

@synth()
def exclusive_range(n, lo, hi):
    """
    Purpose: takes three integers, lo, hi, and n, and returns True if n is between lo and hi, and False if it is either equal to them or outside the range

    >>> exclusive_range(1, 2, 8)
    False
    >>> exclusive_range(2, 2, 10)
    False
    >>> exclusive_range(1, -1, 10)
    True
    >>> exclusive_range(-10, -20, -9)
    True
    """


@specifies("exclusive_range")
@given(st.integers(), st.integers(), st.integers())
def test_exclusive_range(n, lo, hi):
    maybe_valid = exclusive_range(n, lo, hi)
    if (maybe_valid):
        assert n>lo and n<hi, f"output {maybe_valid} does not satisfy invariant"
    else: 
        assert n<=lo or n>= hi, f"output {maybe_valid} does not satisfy invariant"



synth_start(globals())
