from enum import Enum

class Value(Enum):
  ACE = "A"
  TWO = "2"
  THREE = "3"
  FOUR = "4"
  FIVE = "5"
  SIX = "6"
  SEVEN = "7"
  EIGHT = "8"
  NINE = "9"
  TEN = "10"
  JACK = "J"
  QUEEN = "Q"
  KING = "K"

  def __str__(self):
    return self.value

  def before_value(self):
    """
    Returns the value before this value.
    
    Raises:
      ValueError: If this value is Ace, it does not have a value before it"""
    pass

  def after_value(self):
    """
    Returns the value after this value.
    
    Raises:
      ValueError: If this value is King, it does not have a value after it."""
  
  def to_int(self):
    if (self.value == "A"):
      return 1
    elif (self.value == "J"):
      return 11
    elif (self.value == "Q"):
      return 12
    elif (self.value == "K"):
      return 13
    else:
      return int(self)