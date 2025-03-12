from synth.lib.synthfunc import *
from synth.lib.synthexpect import *
from synth.lib.synthdepend import *

# Example 4: Dependent functions, primitive cascading effect
'''
@synth
def random_vowel():
    """ Returns a random vowel """
    pass
'''

class Word:
    def __init__(self, word):
        self.word = word


@synthfunc
@synthexpect("Rachel", 2)
@synthexpect("Attribution to Life", 8)
def count_vowels(str):
    """ Counts the number of vowels there are in a single given string. """
    pass

# count = 0
# for char in str:
#     if char.lower() in "aeiou":
#         count += 1

# return count

# takes in an array of strings, spits out the average number of vowels
@synthfunc
@synthdepend(count_vowels)
@synthexpect(["Hello", "World", "my", "real", "name", "is", "Rachel"], 2)
def average_vowels_count(arrStr):
    """ Takes in an array of strings and returns an int representing the average number of vowels for each string, rounded up """
    pass