from synth.lib.synth import synth, synth_start
from synth.lib.synthdepend import synthdepend


@synth()
def separate_paren_groups(x, y):
    """ 
    Purpose: Givena string containing multiple groups of nested parentheses. Your goal is to
    separate those group into separate strings and return the list of those.
    Separate groups are balanced (each open brace is properly closed) and not nested within each other
    Ignore any spaces in the input string.

    Doctests:
    
    >>> separate_paren_groups('')
    ['']
    >>> separate_paren_groups('()')
    ['()']

    >>> separate_paren_groups('(())')
    ['(())']

    >>> separate_paren_groups('()()')
    ['()', '()']

    >>> separate_paren_groups('( ) (( )) (( )( ))')
    ['()', '(())', '(()())']

    """
synth_start(globals())