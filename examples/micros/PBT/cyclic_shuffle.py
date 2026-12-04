import random
from autosynth import synth_start, synth, specifies, synthdepend
from hypothesis import given, strategies as st
import unittest

@synth()
@synthdepend(random)
def cyclic_shuffle(s): 
    """
    Purpose: Takes a string and shifts its contents a random number of places i.e., 
    moving a character from the end to the beginning. i.e., "abc" might turn into 
    "cab" or "bca" or "abc" (because there are three characters, so up to three different shifts)
    """


@specifies("cyclic_shuffle")
@given(st.text(max_size=100))
def cyclic_shuffle_prop(s):
    shuffle = cyclic_shuffle(s)
    assert shuffle in s+s, f"{shuffle} is the output, and doesn't satisfy invariant"


def powaaaaa(a,b):
    return a**b


@specifies("cyclic_shuffle")
class Class_Test (unittest.TestCase):
    '''
    '''
    def test_abc(self):
        out = cyclic_shuffle("abc")
        print(out)
        self.assertIn(out, ["abc", "bca", "cab"])

    def test_random(self):
        out = powaaaaa(10,2)
        print(out)
        self.assertEqual(out, 100)


synth_start()


