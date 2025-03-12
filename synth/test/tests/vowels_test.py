from synth.lib.synthfunc import *
from synth.lib.synthexpect import *
from synth.lib.synthdepend import *


class Word:
    def __init__(self, word):
        self.word = word

def count_vowels(self, str):
    count = 0
    for char in str:
        if char.lower() in "aeiou":
            count += 1
    
    return count

@synthfunc
@synthdepend(count_vowels)
@synthexpect(["Hello", "World", "my", "real", "name", "is", "Rachel"], 2)
def average_vowels_count(arrStr):
    """ Takes in an array of strings and returns an int representing the average number of vowels for each string, rounded up """
    pass
