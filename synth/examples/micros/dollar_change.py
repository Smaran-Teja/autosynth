from dataclasses import dataclass
from synth.lib.synth import synth, synth_start, specifies, synthdepend
from hypothesis import given, strategies as st

@dataclass
class Money:
    dollars : int
    cents : int


@synth(num_tries = 2)
@synthdepend(Money)
def get_in_cents(money : Money) -> int:
    """ converts money into a total number of cents

    >>> get_in_cents(Money(1,0))
    100

    >>> get_in_cents(Money(5,5))
    505

    """
    pass


@specifies("get_in_cents")
@given(st.builds(Money, st.integers(), st.integers()))
def test_get_in_cents(money):
    out = get_in_cents(money)
    expected = money.dollars * 100 + money.cents
    assert  expected == out, f"Output: {out} \n Expected value: {expected}"


synth_start(globals())
