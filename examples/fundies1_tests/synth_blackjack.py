from dataclasses import dataclass
import random
import sys
from synth.lib.synthfunc import synthfunc
from synth.lib.synthclass import synthclass
from synth.lib.synthdepend import *
from synth.lib.synthexpect import * 

# A Card is a Card(String, String)
@dataclass(frozen=True)
class Card:
  """
  Represents a card that has a suit and value
  """
  suit: str # Clubs, Diamonds, Hearts, Sapdes
  value: str # 1, 2, 3, ... J, Q, K

  def __str__(self):
    """
    Represents this card as a String with the value first, then the suit like "3♣"

    Returns:
      str: card as a String
    """
    return f"{self.value}{self.suit}"
  
  @property
  def value_as_int(self):
    if self.value == "A":
        return 1
    elif self.value in {"K", "Q", "J"}:
        return 10
    else:
        return int(self.value)

# A BlackjackState is a BlackjackState()
@dataclass
class BlackjackState:
  """
  Represents the data that goes into a Black Jack game
  """
  PLAYER_BALANCE = 10000
  DEALER_MIN = 17
  VALID_MOVES = ["HIT", "STAND"]
  PLAYER_CARDS = []
  DEALER_CARDS = []
  SUITS = ["♣", "♦", "♥", "♠"]
  VALUES = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
  DECK = []
  PLAYER_BET = 0

# @synthexpect([Card("♣", "A"), Card("♣", "J"), Card("♣", "5")], 16)
# @synthexpect([Card("♣", "A"), Card("♣", "5")], 15)
# @synthexpect([Card("♣", "2"), Card("♣", "5")], 7)
def sum_cards(hand):
  """
  Gets the maximum sum under 21 of the list of cards by counting their values up. Aces, however, can be worth
  a value of 10 or 1.
  """
  sum_cards = 0
  for card in hand:
    if (card.value == "A"):
      if (21 - sum_cards >= 10):
        sum_cards += 10
      else:
        sum_cards += 1
    else:
      sum_cards += card.value_as_int
  
  return sum_cards

@synthfunc
@synthdepend(Card, sum_cards)
@synthexpect([Card("♣", "A"), Card("♣", "5")], False)
@synthexpect([Card("♣", "A"), Card("♣", "J"), Card("♣", "5")], True)
def validate_deck(deck):
  """
  Validates the deck. A valid deck is a deck that contains at least one combination of cards that sum up to 21 based on black jack counting rules where an Ace has a value of 1 or 10.

  Arguments:
    deck (List of Cards): card deck.
  
  Returns:
    boolean: True if its a valid deck, False otherwise.
  """
  pass

# simple warm up
def get_valid_bet(blackjackState):
  if (blackjackState.PLAYER_BALANCE <= 0):
    print("You have no more money. Bye bye.")
    sys.exit()

  while (True):
    balance = input("\nYou may quit the game writing [Q]. You have ${} balance. What would you like to bet?\n".format(str(blackjackState.PLAYER_BALANCE)))

    if (balance == "q" or balance == "Q"):
      print("Quit game.")
      sys.exit()
    try:
      balance = int(balance)
      if (balance <= 0):
        print("You cannot place a bet that is 0 or less.")
      elif (balance > blackjackState.PLAYER_BALANCE):
        print("Bet is too large. Input another bet, or quit.")
      elif (balance <= blackjackState.PLAYER_BALANCE):
        blackjackState.PLAYER_BET = balance
        return
    except ValueError:
      print("Invalid bet.")  

# simple warm up
def get_valid_choice(blackjackState):

  while (True):
    move = input("Move: \n")
    if move in blackjackState.VALID_MOVES:
      if move.upper() == "HIT":
        return "HIT"
      elif move.upper() == "STAND":
        return "STAND"
    else:
        print("Invalid move.")

def deal(blackjackState):
  """
  Deals the deck initially and receives the player's bet.
  """

  get_valid_bet(blackjackState)
  blackjackState.PLAYER_BALANCE = blackjackState.PLAYER_BALANCE - blackjackState.PLAYER_BET

  print("\nDealing...")
  blackjackState.PLAYER_CARDS.append(blackjackState.DECK.pop())
  blackjackState.DEALER_CARDS.append(blackjackState.DECK.pop())
  blackjackState.PLAYER_CARDS.append(blackjackState.DECK.pop())
  blackjackState.DEALER_CARDS.append(blackjackState.DECK.pop())

  print("Your hands: {}".format(" ".join(str(card) for card in blackjackState.PLAYER_CARDS)))
  print("Dealer's hands: {}".format(" ".join(str(card) for card in blackjackState.DEALER_CARDS)))

  return blackjackState

def play_game(blackjackState):
  """
  Plays the game of BlackJack
  """
  while(sum_cards(blackjackState.PLAYER_CARDS) < 21 and sum_cards(blackjackState.DEALER_CARDS) < 21):
    players_move = input("Choose between the two choices:\n{}\n{}.\n".format("[1] Draw card", "[2] Hold cards"))

    # player draws, dealer draws
    if players_move == "1":
      print("Selected draw")
      blackjackState.PLAYER_CARDS.append(blackjackState.DECK.pop())
      if (sum_cards(blackjackState.DEALER_CARDS) < blackjackState.DEALER_MIN):
        blackjackState.DEALER_CARDS.append(blackjackState.DECK.pop())
        print("Dealer draws.")
        print("Dealer's hands: {}".format(str(" ".join(str(card) for card in blackjackState.DEALER_CARDS))))
      else:
        print("Dealer holds.")
    # player holding, dealer draws until DEALER_MIN then return
    elif players_move == "2":
      while (sum_cards(blackjackState.DEALER_CARDS) < blackjackState.DEALER_MIN):
        blackjackState.DEALER_CARDS.append(blackjackState.DECK.pop())
        print("Dealer draws.")
        print("Dealer's hands: {}".format(str(" ".join(str(card) for card in blackjackState.DEALER_CARDS))))
      return blackjackState
    # invalid response
    else:
      print("Not a valid choice.\n")
    
    print("\n")
    print("Your hands: {}".format(" ".join(str(card) for card in blackjackState.PLAYER_CARDS)))
    print("Dealer's hands: {}".format(str(" ".join(str(card) for card in blackjackState.DEALER_CARDS))))

    # TODO: you can remove this
    print("Player sum: {}".format(str(sum_cards(blackjackState.PLAYER_CARDS))))
    print("Dealer sum: {}".format(str(sum_cards(blackjackState.DEALER_CARDS))))

  return blackjackState

def finalize_game(blackjackState):
  PLAYER_BET = blackjackState.PLAYER_BET
  PLAYER_CARDS = blackjackState.PLAYER_CARDS
  DEALER_CARDS = blackjackState.DEALER_CARDS

  if (sum_cards(PLAYER_CARDS) == sum_cards(DEALER_CARDS)):
    print("Player and dealer tied. No one gets any winnings.")
    blackjackState.PLAYER_BALANCE += PLAYER_BET
  elif (sum_cards(PLAYER_CARDS) == 21):
    print("Player got black jack! Player wins:{} ".format(str(PLAYER_BET * 2)))
    blackjackState.PLAYER_BALANCE += PLAYER_BET * 2
  elif (sum_cards(DEALER_CARDS) == 21):
    print("Dealer got black jack! Dealer take:{}".format(str(PLAYER_BET)))
  elif (sum_cards(PLAYER_CARDS) > 21 and sum_cards(DEALER_CARDS) > 21):
    print("Player and dealer went over 21. No one wins.")
    blackjackState.PLAYER_BALANCE += PLAYER_BET
  elif (sum_cards(PLAYER_CARDS) > 21):
    print("Player went over 21. Dealer take:{}".format(str(PLAYER_BET)))
  elif (sum_cards(DEALER_CARDS) > 21):
    print("Dealer went over 21. Player wins:{} ".format(str(PLAYER_BET * 2)))
    blackjackState.PLAYER_BALANCE += PLAYER_BET * 2
  elif (sum_cards(DEALER_CARDS) > sum_cards(PLAYER_CARDS)):
    print("Dealer is closer to 21. Dealer take:{}".format(str(PLAYER_BET)))
  elif (sum_cards(DEALER_CARDS) < sum_cards(PLAYER_CARDS)):
    print("Player is closer to 21. Player wins:{} ".format(str(PLAYER_BET * 2)))
    blackjackState.PLAYER_BALANCE += PLAYER_BET * 2
  
  return blackjackState

if __name__ == "__main__":
    blackjackState = BlackjackState()

    while(True):
      # instantiating deck
      for s in range (0, 4):
        for v in range(0, 13):
          blackjackState.DECK.append(Card(blackjackState.SUITS[s], blackjackState.VALUES[v]))

      # Make sure the deck is valid
      if (validate_deck(blackjackState.DECK) == False):
        raise ValueError("This deck is not valid")  
      
      # Shuffle the deck if defined
      random.shuffle(blackjackState.DECK)

      # Play the game
      blackjackState = deal(blackjackState)
      blackjackState = play_game(blackjackState)
      blackjackState = finalize_game(blackjackState)