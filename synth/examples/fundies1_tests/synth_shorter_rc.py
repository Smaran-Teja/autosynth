from dataclasses import dataclass
import random
import sys

from synth.lib.synthfunc import synthfunc
from synth.lib.synthclass import synthclass
from synth.lib.synthdepend import *
from synth.lib.synthexpect import * 

VALID_MOVES = ("HIT", "END")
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

def get_valid_move():
    while True:
        move = input("Move: \n")
        if move.upper() in BlackjackGame.VALID_MOVES:
            return move.upper()
        else:
            print("Invalid move.")

### ABOVE WAS THE ONLY THING GIVEN

@synthfunc
@synthexpect([Card("♥", "7"), Card("♥", "A")], 18)
@synthexpect([Card("♣", "10"), Card("♥", "7"), Card("♥", "A")], 18)
@synthexpect([Card("♣", "10"), Card("♥", "7")], 17)
@synthdepend(Card)
def sum_cards(hand: List[Card]) -> int:
   """ In this game of Black Jack, a card's value is the numerical value of the card. However, the if the card is Ace, it is worth either 1 or 11. Given a hand, return the largest possible sum of all the cards under 21. """
   pass

@synthfunc
@synthexpect(BlackjackGame(PLAYER_CARDS=(Card("♣", "10"),),
                           DEALER_CARDS=(Card("♥", "10"), Card("♥", "7")),
                           DECK=(Card("♥", "A"),)),
             BlackjackGame(PLAYER_CARDS=(Card("♣", "10"), Card("♥", "A")),
                           DEALER_CARDS=(Card("♥", "10"), Card("♥", "7")),
                           DECK=()))
@synthdepend(Card, BlackjackGame)
def hit(game: BlackjackGame) -> BlackjackGame:
   """ An action that takes the first card in the deck and adds it to the player's cards. Do not manipulate the original black jack game; Return a new black jack game that represents the new game state. """
   pass

@synthfunc
@synthdepend(random)
def shuffle_list(l : list) -> list:
  """ returns the original list in random order """
  pass
