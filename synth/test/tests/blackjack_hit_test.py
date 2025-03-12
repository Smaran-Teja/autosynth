from dataclasses import dataclass
import random
import sys

from synth.lib.synthfunc import synthfunc
from synth.lib.synthclass import synthclass
from synth.lib.synthdepend import *
from synth.lib.synthexpect import * 

VALID_MOVES = ("HIT", "STAND")
SUITS : tuple = ("♣", "♦", "♥", "♠")
VALUES : tuple = ("A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K")


# A Card is a Card(String, String)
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
    PLAYER_CARDS : tuple = tuple()
    DEALER_CARDS : tuple = (Card("♥", "10"), Card("♥", "7"))
    DECK : tuple = ()

@synthfunc
@synthdepend(Card)
@synthdepend(BlackjackGame)
@synthexpect(BlackjackGame(DECK=(Card("♣", "10"), Card("♦", "A"), Card("♥", "6"))),
             BlackjackGame(DECK=(Card("♦", "A"), Card("♥", "6")), PLAYER_CARDS=(Card("♣", "10"),)))
@synthexpect(BlackjackGame(DECK=(Card("♣", "10"), Card("♦", "A")), PLAYER_CARDS=(Card("♥", "6"),)),
             BlackjackGame(DECK=(Card("♦", "A"),), PLAYER_CARDS=(Card("♥", "6"),Card("♣", "10"))))
def hit(game : BlackjackGame) -> BlackjackGame:
  """ Deal one card to the player"""
  pass
