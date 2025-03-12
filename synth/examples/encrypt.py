
## Example 3: Run-length encoding and function collaborations

#@synth
def encode(input_string : str) -> list:
    """ Implements run-length encoding of a string into a list of tuples """
    pass

#@synth
def decode(lst : list) -> str:
    """ Implements run-length decoding of a list of tuples into a string """
    pass

# Q: How does this test get _connected_ to the @synth query?
# A: This is perhaps a more advanced example, since it requires two functions collaborating...
#@given(text())
def test_decode_inverts_encode(s):
    assert decode(encode(s)) == s