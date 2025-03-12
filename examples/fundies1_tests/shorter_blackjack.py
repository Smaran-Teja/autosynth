from dataclasses import dataclass
import random
import sys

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

@dataclass
class BlackjackGame:
    """
    Represents the data that goes into a Black Jack game
    """
    VALID_MOVES = ["HIT", "STAND"]
    PLAYER_CARDS = []
    DEALER_CARDS = [Card("♦", "10"), Card("♦", "7")]
    SUITS = ["♣", "♦", "♥", "♠"]
    VALUES = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
    DECK = []

def sum_cards(hand):
    """
    Gets the maximum sum under 21 of the list of cards by counting their values up. Aces, however, can be worth
    a value of 10 or 1.
    """
    return sum(card.value_as_int for card in hand)

def get_valid_choice():
    while True:
        move = input("Move: \n")
        if move.upper() in BlackjackGame.VALID_MOVES:
            return move.upper()
        else:
            print("Invalid move.")

def deal():
    """
    Deals the deck initially and receives the player's bet.
    """

    print("\nDealing...")
    BlackjackGame.PLAYER_CARDS.append(BlackjackGame.DECK.pop())
    BlackjackGame.PLAYER_CARDS.append(BlackjackGame.DECK.pop())

    print("Your hands: {}".format(" ".join(str(card) for card in BlackjackGame.PLAYER_CARDS)))

def play_game():
    """
    Plays the game of BlackJack
    """
    while sum_cards(BlackjackGame.PLAYER_CARDS) < 21:
        if (sum_cards(BlackjackGame.PLAYER_CARDS) > sum_cards(BlackjackGame.DEALER_CARDS)):
            print("You win!")
            sys.exit()

        players_move = input("Choose between the two choices:\n{}\n{}.\n".format("[1] Draw card", "[q] Quit"))

        if players_move == "1":
            draw_card = BlackjackGame.DECK.pop()
            print("Selected draw: " + str(draw_card))
            BlackjackGame.PLAYER_CARDS.append(draw_card)
        elif players_move == "q":
            print("\nYou gave up!")
            print("Your hand was at: {} With a sum of: {}".format(" ".join(str(card) for card in BlackjackGame.PLAYER_CARDS), sum_cards(BlackjackGame.PLAYER_CARDS)))
            sys.exit()
        
        print("Your hands: {}".format(" ".join(str(card) for card in BlackjackGame.PLAYER_CARDS)))

def finalize_game():
    if sum_cards(BlackjackGame.PLAYER_CARDS) == 21:
        print("Player got blackjack!")
    elif sum_cards(BlackjackGame.PLAYER_CARDS) > 21:
        print("Player went over 21. Dealer wins!")
    
if __name__ == "__main__":
    blackjackData = BlackjackGame()

    # Instantiating deck
    for s in range(4):
        for v in range(13):
            blackjackData.DECK.append(Card(blackjackData.SUITS[s], blackjackData.VALUES[v]))

    # Shuffle the deck
    random.shuffle(blackjackData.DECK)

    # Play the game
    deal()
    play_game()
    finalize_game()
