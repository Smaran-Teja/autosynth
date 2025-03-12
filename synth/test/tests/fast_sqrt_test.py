from synth.lib.synthfunc import *
from synth.lib.synthexpect import *

@synthfunc
@synthexpect(1.0, 1.0)
@synthexpect(4.0, 2.0) 
def fast_sqrt(x):
   """ Computes the square root of the Float x efficiently """
   pass
