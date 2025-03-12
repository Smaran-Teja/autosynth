from inspect import getsource
from importlib import import_module
import synth.lib.query
import math

def fast_sqrt(n):
  return math.sqrt(n)

synth.lib.globals.MOCK_OPENAI =  """```python\n""" + getsource(fast_sqrt) + """\n```"""

ex = import_module("synth.test.tests.fast_sqrt_test")

assert ex.fast_sqrt is not None
