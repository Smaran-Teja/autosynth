from dataclasses import dataclass
import random

from synth import *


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
@synthexpect([Card("♣", "9"), Card("♠", "4")], 13)
@synthexpect([Card("♣", "10"), Card("♦", "A")], 21)
@synthexpect([Card("♣", "10"), Card("♦", "J")], 20)
@synthexpect([Card("♣", "2"), Card("♦", "J"), Card("♥", "K")], 22)
@synthexpect([Card("♣", "10"), Card("♦", "A"), Card("♥", "6")], 17)
def sum_cards(hand : list):
    """
    Gets the maximum sum under 21 of the list of cards by counting their values up. Aces, however, can be worth
    a value of 11 or 1.
    """
    pass

def get_valid_choice():
    while True:
        move = input("Move: \n")
        if move.upper() in BlackjackGame.VALID_MOVES:
            return move.upper()
        else:
            print("Invalid move.")

@synthfunc
@synthdepend(Card)
@synthdepend(BlackjackGame)
@synthexpect(BlackjackGame(DECK=(Card("♣", "10"), Card("♦", "A"), Card("♥", "6"))),
             BlackjackGame(DECK=(Card("♦", "A"), Card("♥", "6")), PLAYER_CARDS=(Card("♣", "10"),)))
@synthexpect(BlackjackGame(DECK=(Card("♣", "10"), Card("♦", "A")), PLAYER_CARDS=(Card("♥", "6"),)),
             BlackjackGame(DECK=(Card("♦", "A"),), PLAYER_CARDS=(Card("♥", "6"),Card("♣", "10"))))
def hit(game : BlackjackGame) -> BlackjackGame:
  """ Deal one card to the player """
  pass

@synthfunc
@synthdepend(Card)
@synthdepend(BlackjackGame)
@synthdepend(hit)
@synthexpect(BlackjackGame(DECK=(Card("♣", "10"), Card("♦", "A"), Card("♥", "6"))),
             BlackjackGame(DECK=(Card("♥", "6"),), PLAYER_CARDS=(Card("♣", "10"), Card("♦", "A"))))
def deal_initial(game : BlackjackGame) -> BlackjackGame:
    """
    Deals initial two cards to the player
    """
    pass

@synthfunc
@synthdepend(Card)
@synthexpect(Card("♣", "10"), "10♣")
@synthexpect(Card("♦", "A"), "A♦")
def render_card(c : Card) -> str:
  """ displays a card as a string """
  pass

@synthfunc
@synthdepend(Card, BlackjackGame, render_card)
@synthexpect(BlackjackGame(PLAYER_CARDS=(Card("♣", "10"), Card("♦", "A"))),
             "10♣ A♦")
def render_player_hand(g : BlackjackGame) -> str:
  """ displays the players cards as a string """
  pass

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


def shuffle_list(l : list) -> list:
  """ returns the original list in random order """
  return list(random.sample(l, len(l)))

# without something like check-random, not clear how to write synthexpect...
# have to test manually and tweak docstring (to prompt more & bust cache) if it isn't right
def len_is_52(g : BlackjackGame) -> bool:
  return len(g.DECK) == 52

test_game = add_to_deck(BlackjackGame(), 52)
def has_changed_deck(newg : BlackjackGame) -> bool:
  return newg.DECK != test_game.DECK

@synthfunc
@synthdepend(BlackjackGame)
@synthdepend(shuffle_list)
@synthexpect(add_to_deck(BlackjackGame(), 52), len_is_52)
@synthexpect(test_game, has_changed_deck)
def shuffle_deck(BlackjackGame) -> BlackjackGame:
  """ creates a new game by shuffling the DECK field of the old game  """
  pass

@synthfunc
@synthdepend(Card)
@synthdepend(BlackjackGame)
@synthdepend(sum_cards)
@synthexpect(BlackjackGame(PLAYER_CARDS=(Card("♣", "10"), Card("♦", "A"))), "player")
@synthexpect(BlackjackGame(PLAYER_CARDS=(Card("♣", "10"), Card("♦", "J"))), "player")
@synthexpect(BlackjackGame(PLAYER_CARDS=(Card("♣", "10"), Card("♦", "J"), Card("♦", "3"))), "dealer")
@synthexpect(BlackjackGame(PLAYER_CARDS=(Card("♣", "10"), Card("♦", "5"))), "dealer")
@synthexpect(BlackjackGame(PLAYER_CARDS=(Card("♣", "10"), Card("♦", "7"))), "dealer")
def winner(BlackjackGame) -> str:
    """ based on the current cards, reports if the player won ("player") or the dealer won ("dealer") """
    pass


