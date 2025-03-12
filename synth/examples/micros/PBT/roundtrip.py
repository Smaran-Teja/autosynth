from hypothesis import given
import hypothesis.strategies as st
from synth.lib.synth import specifies, synth
from synth.lib.synth import synth_start

@synth()
def encode(str):
    """
    Purpose: encodes given character to a number that represents its position in the alphabet

    >>> encode("a")
    1
    >>> encode ("b")
    2
    >>> encode("z")
    26

    """
    pass


@synth()
def decode(num): 
    """
    Purpose: decodes a given number into a character in the alphabet, where the number represents the position of character in the alphabet
    
    >>> decode(1)
    'a'

    >>> decode(3)
    'c'

    >>> decode(26)
    'z'

    """
    pass


@specifies("decode")
@given(st.characters(categories = ["Ll"]))
def test_roundtrip(str):
    assert decode(encode(str)) == str




synth_start(globals())




