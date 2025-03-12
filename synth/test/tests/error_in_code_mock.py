from inspect import getsource
from importlib import import_module
import synth.lib.query
import math

synth.lib.globals.MOCK_OPENAI =  """```python
def function_to_do_something(x):
    return some_undefined_fn(x)
```"""


ex = import_module("synth.test.tests.error_in_code_test")


assert ex.function_to_do_something is None
