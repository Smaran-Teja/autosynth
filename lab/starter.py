import os

os.environ["OPENAI_API_KEY"] = "API_KEY_GOES_HERE"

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
@synthexpect(Clock(10,59,59), lambda c: c.minutes <= 60 and c.seconds <= 60)
def add_second(c : Clock):
    """ adds one second to a clock """
    pass

# Lab starter code
@dataclass(frozen=True)
class Card:
  """
  Represents a card that has a suit and value
  """
  suit: str # Clubs, Diamonds, Hearts, Spades
  value: str # A, 2, 3, ... J, Q, K

@dataclass(frozen=True)
class BlackjackGame:
    """
    Represents the data that goes into a Black Jack game
    """
    player_cards : tuple = tuple()
    dealer_cards : tuple = (Card("♥", "10"), Card("♥", "7"))
    deck : tuple = ()

# Task: Given the above data definitions, design functions to add cards to the
# deck, shuffle, deal cards to the player, display the current hand, and score
# the game (i.e., determine if the player won or not). This first version
# intentionally involves no betting, only a single player, and the dealers hand
# is hardcoded.
