from synth.examples.projects.klondike.model.basic_card import BasicCard


class CascadePile():
  def __init__(self):
    self.invisible_cards = [] # first index indicating the bottom of the stack of cascade pile 
    self.visible_cards = [] # last index indicating the top of the stack of the cascade pile

  def add_visible_cards(self, cards):
    """
    Adds visible cards to this Cascade Pile.

    Args:
      cards (List[BasicCard]): list of cards
    """
    for card in cards:
      self.visible_cards.push(card)

  def add_visible_card(self, card):
    """
    Adds a visisble card to this Cascade Pile.
    
    Args:
      card (BasicCard): card
    """
    self.visible_cards.append(card)

  def add_invisible_card(self, card):
    """
    Adds invisible card to this Cascade Pile.

    Args:
      card (BasciCard): card
    """
    self.invisible_cards.append(card)

  def remove_visible_cards(self, depth):
    """
    Removes visible cards from this cascade pile given a depth. For example, if the depth was 2, you will remove 2 cards from the top of this cascade pile.

    Args:
      depth (int): number of cards deep

    Returns:
      List[BasicCard]: a copy of the visible cards we removed
    """
    if (len(self.visible_cards) < depth):
      raise ValueError()
    
    cards_removed = []
    for i in range(0, depth):
      cards_removed.insert(0, self.visible_cards.pop())
    
    if (len(self.visible_cards) == 0):
      if (len(self.invisible_cards) != 0):
        self.visible_cards.append(self.invisible_cards.pop())
    
    return cards_removed
  
  def view_card_at(self, depth):
    """
    Views the card at a given depth in the cascade pile. Does not mutate the pile, just returns a copy to view.

    Args:
      depth (int): number of cards deep

    Returns:
      BasicCard: a copy of the card at the depth
    """
    size = self.size()
    index = size - depth
    
    if (index < 0):
      raise ValueError()
    
    if (len(self.invisible_cards) > index):
      raise ValueError()
    
    index -= len(self.invisible_cards)
    if (index < 0 or len(self.visible_cards) <= index):
      raise ValueError()
    
    return BasicCard(self.visible_cards[index].suit, self.visible_cards[index].value)
  
  def size(self):
    """
    Gets the size of this cascade pile, which is the sum of the lengths of the visible cards and the invisible cards list.
    
    Returns:
      int: size
    """
    return len(self.invisible_cards) + len(self.visible_cards)

  def is_card_visible(self, card_index):
    """
    """
    size = self.size()

    if (card_index >= size):
      raise ValueError()
    
    if (len(self.invisible_cards) > card_index):
      return False 
    
    card_index -= len(self.invisible_cards)
    if (card_index > len(self.visible_cards)):
      raise ValueError()
    
    return True

    

