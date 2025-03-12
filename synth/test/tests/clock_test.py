from synth import *

# Example:
@dataclass
class Clock:
    """ Class for storing 24hr clock time: hours, minutes, seconds"""
    hours: int
    minutes: int
    seconds: int

@synthfunc
@synthdepend(Clock)
@synthexpect(Clock(10,1,1), Clock(10,1,2))
@synthexpect(Clock(10,1,59), Clock(10,2,0))
def add_second(c : Clock):
    """ adds one second to a clock """
    pass
