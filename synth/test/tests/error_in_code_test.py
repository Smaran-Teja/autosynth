from synth.lib.synthfunc import *
from synth.lib.synthexpect import *

@synthfunc
@synthexpect(1.0, 1.0)
@synthexpect(2.0, 2.0) 
def function_to_do_something(x):
   """ Blah! """
   pass
