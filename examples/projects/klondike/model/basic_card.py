class BasicCard():
  def __init__(self, suit, value):
    if (suit == None or value == None):
      raise ValueError()
    
    self.suit = suit
    self.value = value

  def __str__(self):
    """
    Renders a card with its value followed by its suit. Here is an example:
    "3♡".

    Returns:
      String: The formatted card
    """
    return str(self.value) + str(self.suit)
  
  def __eq__(self, other):
    """
    Override the equality comparison for instances of BasicCard. A BasicCard is equal to another object if the object is BasicCard with the same suit and value.
    """
    if isinstance(other, BasicCard):
        return self.suit.name == other.suit.name and self.value.name == other.value.name
    return False

  def __hash__(self):
    """
    Override the hashcode creation for instances of BasicCard
    """
    return hash((self.value, self.suit))