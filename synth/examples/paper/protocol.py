from hypothesis import given
import hypothesis.strategies as st
from synth.lib.synth import specifies, synth
from synth.lib.synth import synth_start
import string

@synth(num_tries = 2)
class protocol(object):
    """
    Purpose: A class that can encode and decode characters.

    >>> p = protocol()
    >>> p.encode("a")
    97

    >>> p.encode("b")
    98

    >>> p.decode(122)
    'z'

    """

    def __init__():
        return None

    def encode(str):

        pass

    def decode(num):
        pass


@specifies("protocol")
@given(st.text(alphabet=string.ascii_letters, max_size=1, min_size=1))
def test_roundtrip(str):
    p = protocol()
    encoded = p.encode(str)
    decoded = p.decode(encoded)
    assert decoded == str, f"roundtrip output: {decoded} does not equal original string {str}"

synth_start(globals())
