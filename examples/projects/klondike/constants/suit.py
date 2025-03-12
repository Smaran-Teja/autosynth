from enum import Enum

from synth.examples.projects.klondike.constants.suit_color import SuitColor

class Suit(Enum):
  CLUBS = "♣"
  SPADES = "♠"
  HEARTS = "♡"
  DIAMONDS = "♢"

  def __str__(self):
    return self.value

  def get_suit_color(self):
    """
    Gets the suit color of this suit. If the suit is Clubs or Spades, the suit color is Black. Otherwise, the suit color is Red.
    
    Returns:
      SuitColor: suit color, red or black
    """
    if (self.equals(Suit.CLUBS) or self.equals(Suit.SPADES)):
      return SuitColor.BLACK
    else:
      return SuitColor.RED