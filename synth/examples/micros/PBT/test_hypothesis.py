from hypothesis import given
import hypothesis.strategies as st
from synth.lib.synth import specifies, synth
from synth.lib.synth import synth_start



@synth()
def findLargest(nums):
  """ 
    Purpose: finds the largest element in the given list of numbers

    >>> findLargest ([1,2,3,4])
    4

    >>> findLargest([-1, -5, -10, -2])
    -1

    """
  pass

# for every given list of numbers, the output should be >= every element of the initial list
@specifies("findLargest")
@given(st.lists(st.integers(), min_size = 0)) 
def test_largest(nums):

  def isLargest(nums):
    maybe_largest = findLargest(nums)
    bools = map(lambda x: maybe_largest>=x, nums)
    return not (False in bools)
  
  assert isLargest(nums), f"{findLargest(nums)} is the output, and doesn't satisfy invariant"

# for every given list of numbers, the output should be an element of initial list
@specifies("findLargest")
@given(st.lists(st.integers(), min_size = 1)) 
def test_membership(nums):
  assert findLargest(nums) in nums, f"{findLargest(nums)} is the output, and doesn't satisfy membership invariant"

synth_start(globals())