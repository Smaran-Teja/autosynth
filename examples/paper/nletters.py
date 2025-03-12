from synth.lib.synth import synth, synth_start
from synth.lib.synthdepend import synthdepend


@synth()
def nextLetter(x):
    """
    Purpose: Given a letter, returns the letter after it in the alphabet

    >>> nextLetter('a')
    'b'
    >>> nextLetter('b')
    'c'
    >>> nextLetter('z')
    'a'
    >>> nextLetter('A')
    'B'
    >>> nextLetter('B')
    'C'
    >>> nextLetter('Z')
    'A'

    """
    pass
@synth()
@synthdepend(nextLetter)
def twoLettersAfter(x):
    """
    Purpose: Given a letter, returns the letter two letters after it in the alphabet

    >>> twoLettersAfter('a')
    'c'
    >>> twoLettersAfter('b')
    'd'
    >>> twoLettersAfter('z')
    'b'
    >>> twoLettersAfter('A')
    'C'
    >>> twoLettersAfter('B')
    'D'
    >>> twoLettersAfter('Y')
    'A'
    >>> twoLettersAfter('Z')
    'B'
    """
    pass

synth_start(globals())
