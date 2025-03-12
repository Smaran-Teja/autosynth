from synth.lib.synth import synth, synth_start
from synth.lib.synthdepend import synthdepend


@synth()
def binaryAdd(x, y):
    """ 
    Purpose: Given a two binary numbers as strings, returns the sum of the numbers

    Doctests:

    >>> binaryAdd('1', '0')
    '1'

    >>> binaryAdd('1', '1')
    '10'

    >>> binaryAdd('101', '11')
    '1000'

    >>> binaryAdd('1001', '110')
    '1111'
    """
synth_start(globals())
print(binaryAdd('1000', '1010'))
