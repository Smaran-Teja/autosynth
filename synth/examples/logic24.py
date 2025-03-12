#!/usr/bin/env python3

import string
from hypothesis import given
import hypothesis.strategies as st
from synth.lib.synth import specifies, synth, synthdepend
from synth.lib.synth import synth_start


@synth(num_tries = 5)
class protocol(object):
    """
    Purpose: A class that can encode and decode characters.

    >>> p = protocol()
    >>> p.encode("a")
    1

    >>> p.encode("b")
    3

    """

    # >>> p.encode("A")
    # 2
    # >>> p.decode(4)
    # 'B'

    def __init__():
        return None

    def encode(str):
        """
        Purpose: encodes given character to appropriate number.
        """
        pass

    def decode(num):
        """
        Purpose: decodes a given number into a character in the alphabet.
        """
        pass

# @specifies("protocol")
# @given(st.text(alphabet=string.ascii_letters, max_size=1, min_size=1))
# def test_roundtrip(str):
#     p = protocol()
#     encoded = p.encode(str)
#     decoded = p.decode(encoded)
#     assert decoded == str, f"roundtrip output: {decoded} does not equal original string {str}"

@specifies("protocol")
@given(st.text(alphabet=string.ascii_letters, max_size=1, min_size=1))
def test_str_bounds(str):
    p = protocol()
    encoded = p.encode(str)
    assert encoded >= 0 and encoded <= 52, f"encode output: \"encode({str}) = {encoded}\" =  is not in range [0, 52]"

synth_start(globals())
