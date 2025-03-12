from hypothesis import given
import hypothesis.strategies as st
from synth.lib.synth import specifies, synth
from synth.lib.synth import synth_start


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
        """
        Purpose: encodes given character to its appropriate ASCII number. 

        Encode Doctests: 
        >>> p = protocol()
        >>> p.encode("a")
        97

        >>> p.encode("b")
        98

        >>> p.encode("z")
        122

        """

        pass

    def decode(num):
        """
        Purpose: decodes a given number into a character in the alphabet,
        where the number represents the ASCII code of the character.
        
        Decode Doctests:
        >>> p = protocol()
        >>> p.decode(97)
        'a'

        >>> p.decode(99)
        'c'

        >>> p.decode(122)
        'z'

        """
        pass


@specifies("protocol")
@given(st.characters(codec = "latin-1"))
def test_roundtrip(str):
    p = protocol()
    encoded = p.encode(str)
    decoded = p.decode(encoded)
    assert decoded == str, f"roundtrip output: {decoded} does not equal original string {str}"


@specifies("protocol")
@given(st.characters(codec = "latin-1"))
def test_encode_valid_num(str):
    p = protocol()
    encoded = p.encode(str)
    assert encoded >= 0 and encoded <= 256, f"encode output: \"encode({str}) = {encoded}\" =  is not in range [0, 256]"

synth_start(globals())
