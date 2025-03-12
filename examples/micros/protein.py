from synth.lib.synth import synth, synth_start, specifies, synthdepend
from hypothesis import given, strategies as st

@synth()
def high_protein(grams: int, totalCalories: int) -> bool:
    """ tells us if a product is high in protein, where it is considered high in protein if grams is less than a tenth of total calories.


    >>> high_protein(10, 200)
    True

    >>> high_protein(9,90)
    False

    >>> high_protein(8,40)
    False

    """
    pass


@specifies("high_protein")
@given(st.integers(), st.integers())
def test_high_protein(grams: int, totalCalories: int):
    out = high_protein(grams, totalCalories)
    expected = (grams < (totalCalories/10))
    assert  expected == out, f"Output: {out} \n Expected value: {expected}"


synth_start(globals())
