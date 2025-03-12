from dataclasses import dataclass

from synth.lib.synthfunc import *
from synth.lib.synthdepend import *
from synth.lib.synthexpect import * 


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

testClock = add_second(Clock(23, 59, 59))
print("{} hours, {} minutes, {} seconds".format(str(testClock.hours), str(testClock.minutes), str(testClock.seconds)))
