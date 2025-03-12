import random
from inspect import getsource
from importlib import import_module
import synth.lib.query
import math
from typing import List

def average_vowels_count(arrStr):
    """ Takes in an array of strings and returns an int representing the average number of vowels for each string, rounded up """
    total_vowels = 0
    for s in arrStr:
        vowels = 'aeiouAEIOU'
        count = sum(1 for char in s if char in vowels)
        total_vowels += count

    average_vowels = total_vowels / len(arrStr)
    return math.ceil(average_vowels)
synth.lib.globals.MOCK_OPENAI =  """```python\n""" + getsource(average_vowels_count) + """\n```"""

ex = import_module("synth.test.tests.vowels_test")


assert ex.average_vowels_count is not None
