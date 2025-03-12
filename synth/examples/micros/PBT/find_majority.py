from synth.lib.synth import synth, synth_start, specifies
from hypothesis import given, strategies as st

@synth()
def find_majority(lon):
    """
    Purpose: Given a list of numbers, find the majority element in the list (one that appears more than half the time)
    or -1 if no majority element exits. do not use Counter 

    >>> find_majority([1,1,1,1,2,2,3])
    1
    >>> find_majority([1,2,3,4])
    -1
    >>> find_majority([1,2,3,4,5,5,5,5])
    -1
    
    """

@specifies("find_majority")
@given(st.lists(st.integers()))
def test_majority(lon):
    maybe_maj = find_majority(lon)

    def validCount():
        count = 0
        for num in lon:
            if (num == maybe_maj):
                count += 1

        return count > len(lon)/2
    
    if(maybe_maj != -1):
        assert validCount, f"output {maybe_maj} does not satify invariant"

synth_start(globals())