from synth.examples.projects.klondike.model.basic_card import BasicCard


class DrawPile():
  def __init__(self, cards, num_draw):
    """
    Initiates a DrawPile

    Args:
      cards (List[BasicCard]): list of cards we need to distribute to the visible draw card pile and the rest of the deck
      num_draw (int): number of visible draw cards we need to initialize
    """
    self.visible_cards = []

    for i in range(0, num_draw):
      if (i <= len(cards) - 1):
        self.visible_cards.append(cards[i])

    self.card_deck = []
    if (num_draw < len(cards)):
      for item in cards[num_draw:]:
        self.card_deck.append(item)
  
  def view_draw(self):
    """
    Views the top draw card that you can take from. The top draw card is the first index of the visible cards list

    Returns:
      BasicCard: a copy of the top draw card
    """
    if (len(self.visible_cards) == 0):
      raise RuntimeError()
    
    return BasicCard(self.visible_cards[0].suit, self.visible_cards[0].value)

  def view_draw_cards(self):
    """
    Views all the visible draw cards
    
    Returns:
      List[BasicCard]: all the draw cards, where the first index indicates the top draw card
    """

    draw_cards_copy = []
    for card in self.visible_cards:
      draw_cards_copy.append(BasicCard(card.suit, card.value))
    
    return draw_cards_copy
  
  def draw(self):
    """
    Takes the top draw card from the visible cards to the user
    
    Return:
      BasicCard: the top draw card
    """
    if (len(self.visible_cards) == 0):
      raise RuntimeError()
    
    if (len(self.card_deck) != 0):
      move_card = self.card_deck.pop(0)
      self.visible_cards.append(move_card)
    
    return self.visible_cards.pop(0)
  
  def size(self):
    """
    Returns the size of this draw pile, which is the sume of the length of draw cards and the rest of the deck
    
    Returns:
      int: size of draw pile
    """
    return len(self.card_deck) + len(self.visible_cards)
  
  def discard_draw(self):
    """
    Discards the first visible draw cards and puts it on the bottom of card deck
    """
    if (len(self.visible_cards) == 0):
      raise RuntimeError()

    discarding_card = self.visible_cards.pop(0)
    self.card_deck.append(discarding_card)
    attaching_card = self.card_deck.pop(0)
    print("attaching card: " + str(attaching_card))
    self.visible_cards.append(attaching_card)

  def can_discard_draw(self):
    """
    Determines whether or not a user can discard a draw.
    
    Returns:
      boolean: True, if you can discard it, false if not
    """
    if (len(self.visible_cards) == 0 and len(self.card_deck) == 0):
      return False
    elif (len(self.visible_cards) == 1 and len(self.card_deck) == 0):
      return False 

    return True
  
  def get_num_draw(self):
    """
    Gets the number of draw cards visible.
    
    Returns:
      int: the number of draw cards visible
    """
    return len(self.visible_cards)

  