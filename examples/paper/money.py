from dataclasses import dataclass
from synth.lib.synthdepend import synthdepend
from synth.lib.synth import synth, synth_start, specifies
from hypothesis import given, strategies as st

@dataclass
class Money:
    dollars : int
    cents : int


@synth()
@synthdepend(Money)
def get_in_cents(money : Money) -> int:
    """ converts money into a total number of cents

    >>> get_in_cents(Money(1,0))
    100

    >>> get_in_cents(Money(5,5))
    505

    """
    pass


synth_start(globals())
