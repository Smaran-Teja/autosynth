from synth.lib.synth import synth, synth_start, synthdepend

@synth()
def numWords(string):
    """ Returns the number of words in the given string
    >>> numWords("Hello what is your name?")
    5
    
    >>> numWords("")
    0

    >>> numWords("Hi")
    1
    """
    pass


@synth()
@synthdepend(numWords)
def avgLengthOfWord(string):
    """ Returns the average length of a word in the given string. Be sure not to include punctuation in the word length.

    >>> avgLengthOfWord ("Hello what is you name?")
    3.6

    >>> avgLengthOfWord ("I will run fast")
    3
    
    >>> avgLengthOfWord ("")
    0

    >>> avgLengthOfWord ("Hi.")
    2

    """
    pass



synth_start(globals())