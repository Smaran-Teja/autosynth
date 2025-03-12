## CODE
```python
from dataclasses import dataclass
from synth.lib.synthdepend import *
from synth.lib.synthfunc import *
from synth.lib.synthexpect import *

@synthfunc
@synthexpect(3, 9)
@synthexpect(3, 4)
def b_sqrt(num: float) -> float:
  """ Square roots the given number """
  pass

@synthfunc
@synthexpect(4, 2)
@synthexpect(9, 3)
def g_sqrt(num: float) -> float:
  """ Square roots the given number """
  pass


@dataclass
class Point():
  x: int
  y: int

@synthfunc
@synthexpect(Point(0, 0), Point(3, 4), 5)
@synthdepend(Point, b_sqrt)
def get_distance(p1: Point, p2: Point) -> float:
  """ Gets the distance between point 1 and point 2 """
  pass
```

## EXECUTION
```
python -m synth.examples.micros.test_exceptions
   [synth] b_sqrt:     𐄂 failed validation 
  b_sqrt([3]) ≠ 4 
   [synth]  b_sqrt (attempt 2/3):     𐄂 failed validation 
  b_sqrt([3]) ≠ 4 
   [synth]  b_sqrt (attempt 3/3):     𐄂 failed validation 
  b_sqrt([3]) ≠ 4 
   [synth] b_sqrt: abandoning 
   [synth] g_sqrt:     ✓    ✓     (caching valid response) 
   [synth] get_distance:     𐄂 failed validation 
  Error raised trying to run test get_distance([Point(x=0, y=0), Point(x=3, y=4)]) = 5:  
  ['Traceback (most recent call last):\n', '  File "/Users/Rachel/Development/SYNTH/synth/lib/synthfunc.py", line 99, in synthfunc\n    if not (synth_func(*copy.deepcopy(test[0])) == test[1]):\n            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n', '  File "<string>", line 3, in get_distance\n', "NameError: name 'sqrt' is not defined\n"] 
   [synth]  get_distance (attempt 2/3):     𐄂 failed validation 
  Error raised trying to run test get_distance([Point(x=0, y=0), Point(x=3, y=4)]) = 5:  
  ['Traceback (most recent call last):\n', '  File "/Users/Rachel/Development/SYNTH/synth/lib/synthfunc.py", line 99, in synthfunc\n    if not (synth_func(*copy.deepcopy(test[0])) == test[1]):\n            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n', '  File "<string>", line 3, in get_distance\n', "NameError: name 'sqrt' is not defined\n"] 
   [synth]  get_distance (attempt 3/3):     ✓     (caching valid response) 
```

## ANALYSIS
`get_distance` source code:
```python
def get_distance(p1: Point, p2: Point) -> float:
    """ Gets the distance between point 1 and point 2 """
    from math import sqrt
    return sqrt((p2.x - p1.x) ** 2 + (p2.y - p1.y) ** 2)
```

`get_distance` successfully implemented itself despite depending on a bad version of square rooting. Do we want this? Or do we want it to strictly always use what dependencies it was given? Maybe its good to have flexibility, because as a programmer maybe you want to be like "oh *maybe* you could use this to help implement this efficiently, but maybe not. Either way, I don't care, just implement it well."