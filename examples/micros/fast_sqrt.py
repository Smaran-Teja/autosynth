from synth.lib.synth import synth, synth_start


@synth()
def fast_sqrt(x):
   """ Computes the square root of the Float x efficiently 
   >>> fast_sqrt(4.0)
   2.0

   >>> fast_sqrt(1.0)
   1.0
   """
   pass


synth_start(globals())