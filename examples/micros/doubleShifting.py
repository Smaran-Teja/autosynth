from synth.lib.synth import synth, synth_start
from synth.lib.synthdepend import synthdepend


@synth()
def nextLetter(x):
    """ 
    Purpose: Given a letter, returns the letter after it in the alphabet

    Doctests:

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
@synth()
@synthdepend(nextLetter)
def twoLettersAfter(x):
 """ 
    Purpose: Given a letter, returns the letter two letters after it in the alphabet

    Doctests:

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

@synth()
@synthdepend(nextLetter, twoLettersAfter)
def NLettersAfter(x, y):
 """ 
    Purpose: Given a letter x and a whole number y, returns the letter y letters after it in the alphabet

    Doctests:

    >>> NLettersAfter('a', 0)
    'a'

    >>> NLettersAfter('b', 1)
    'c'

    >>> NLettersAfter('z', 26)
    'z'

    >>> NLettersAfter('A', 0)
    'A'

    >>> NLettersAfter('B', 27)
    'C'
    
    >>> NLettersAfter('Y', 3)
    'B'
    
    >>> NLettersAfter('Z', 25)
    'Y'

    """



synth_start(globals())
