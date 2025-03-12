from synth.lib.synth import synth, synth_start


@synth()
def sortNums(x):
    """ 
    Purpose: Sorts the given list of numbers in ascending order 

    Doctests:

    >>> sortNums([])
    []

    >>> sortNums([1, 2, 4, 4, 3])
    [1, 2, 3, 4, 4]

    >>> sortNums([1, 2, 2, 1, -1])
    [-1, 1, 1, 2, 2]

    >>> sortNums([10, 3.1415, 7, -9.9885, -9.9885])
    [-9.9885, -9.9885, 3.1415, 7, 10]

    """


synth_start(globals())
