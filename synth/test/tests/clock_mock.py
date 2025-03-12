import random
from importlib import import_module

import synth.lib.globals

synth.lib.globals.MOCK_OPENAI =  """```python
def add_second(c: Clock):
    c.seconds += 1
    if c.seconds >= 60:
        c.seconds = 0
        c.minutes += 1
        if c.minutes >= 60:
            c.minutes = 0
            c.hours += 1
            if c.hours >= 24:
                c.hours = 0
    return c
```"""
ex = import_module("synth.test.tests.clock_test")

assert ex.add_second is not None
