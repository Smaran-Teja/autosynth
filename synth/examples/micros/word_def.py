from synth.lib.synth import synth, synth_start, specifies, synthdepend
from hypothesis import given, strategies as st

class Letter:
    def __init__(self, char):
        self.char = char
    
    def is_vowel(self):
        str_vowels = "aeiouAEIOU"
        return self.char in str_vowels

@synth(num_tries = 2)
@synthdepend(Letter)
class Word: 
    """
    Purpose: Represents a word as a list of letters
    >>> Word(["B", "o", "b"]).count_vowels()
    1
    >>> hello = Word(["H", "e", "l", "l", "o"])
    >>> hello.count_vowels()
    2
    >>> Word([]).count_vowels()
    0
    """ 
    def __init__(self, letters):
        self.letters = letters # array of Letters

    def count_vowels(self):
        """
        Purpose: Counts the number of vowels in this word

        """
        pass


@specifies("Word")
@given(st.characters(codec = "latin-1"))
def word_prop(n1):
    word: Word = Word(n1)
    def isNatNum():
        return word.count_vowels() >= 0
    assert isNatNum(), f"{word.count_vowels()} is the output, and doesn't satisfy invariant"
            


synth_start(globals())