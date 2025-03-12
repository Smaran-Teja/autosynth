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

import synth.lib.globals
synth.lib.globals.SHOW_GPT_CONTENT = True
synth.lib.globals.CACHE_FLAG = False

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
@synthexpect(BlackjackGame(), 1, BlackjackGame(DECK=(Card("♣","A"),)))
@synthexpect(BlackjackGame(), 4, BlackjackGame(DECK=(Card("♣","A"),Card("♦","A"),Card("♥","A"),Card("♠","A"))))
@synthexpect(BlackjackGame(), 6, BlackjackGame(DECK=(Card("♣","A"),Card("♦","A"),Card("♥","A"),Card("♠","A"),Card("♣","2"),Card("♦","2"))))
def add_to_deck(game : BlackjackGame, num_cards : int) -> BlackjackGame:
  """ adds a certain number of (distinct) cards to the deck, in round-robin style going through
      the suits, starting from A, then 2, etc. """
  pass
