from synth.lib.synthfunc import *
from synth.lib.synthdepend import * 


## going to enforce type annotations

## In order to have functions that can take Classes as synth_depend then we need to modify query
## being able to cache will be harder, need to look into that



###@synth
###class MyClock:
###  """Create a 24 hour clock class with functions that allow users to change the time, keep the minutes and hours and seconds""" 
###  pass 


class Clock:
    """A 24 hour clock class with functions that allow the user to change the time, with fields hours and minutes as integers"""
    def __init__(self, hours, mins):
        self.hours = hours
        self.mins = mins 

    def add_time(self, other_time):
        if isinstance(other_time) == Clock:
            combined_minutes = self.mins + other_time.mins
            combined_hours = self.hours + other_time.hours 
            self.minutes = combined_minutes % 60 
            self.hours  = (combined_minutes // 60) + (combined_hours % 24) 
        else: 
            print("Not a valid response") 

@synthfunc
@synthdepend(Clock)
def time_change(clock_instance): 
    """Write a function that can change the time of a Clock object"""
    pass 