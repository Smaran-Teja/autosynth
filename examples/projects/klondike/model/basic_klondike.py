import random

from synth.examples.projects.klondike.constants.suit import Suit
from synth.examples.projects.klondike.constants.suit_color import SuitColor
from synth.examples.projects.klondike.constants.value import Value
from synth.examples.projects.klondike.model.basic_card import BasicCard
from synth.examples.projects.klondike.model.cascade_pile import CascadePile
from synth.examples.projects.klondike.model.draw_pile import DrawPile

class BasicKlondike():
  """
  Represents a game of Solitare that starts off with a 52-deck card with four suits ranging from Ace to King. However, the game can be started with any equal-length consecutive-value suit starting from Ace. For example, a deck with three suits of Hearts and one suit of Spades ranging from Ace to Five is considered a valid deck.

  A "Foundation" pile is the top set of cards that contain all the organized suits starting from ace.

  A "Cascade" pile is the bottom set of cards where each pile starts off with a number of face down cards, except the last one is face up. You can move cards around like in a typical game of Solitare; You can only put face up cards on top of the opposite suit color and if the card is one value below the one you're putting in onto.

  A "Draw" pile is the rest of the deck of the cards where a certain number of cards are face up with the rest being face down and you can draw from the first one or discard the first one to the bottom of the face down cards. You can draw the first card and place it into a Cascade pile or a Foundation pile.

  The highest value of the deck can be placed in an empty cascade pile.
  """

  """
  Creates an unstarted Klondike game with empty piles all around and a 52-card deck.
  """
  def __init__(self):
    self.started = False # (boolean) Determines whether or not the game has started
    self.num_draw = None # (int) Maximum number of draw cards there can be
    self.foundation = [] # (List[Stack[Card]]) List of the foundation piles
    self.cascade = [] # (List[CascadePile]) List of the cascade piles 
    self.draw_pile = None # (DrawPile) Draw pile with the draw cards that are visible
    self.highest_value = None # (String) Highest value of the deck
    
    self.suits = [Suit.CLUBS, Suit.DIAMONDS, Suit.HEARTS, Suit.SPADES]
    self.values = [Value.ACE, Value.TWO, Value.THREE, Value.FOUR, Value.FIVE, Value.SIX, Value.SEVEN, Value.EIGHT, Value.NINE, Value.TEN, Value.JACK, Value.QUEEN, Value.KING]
    self.suit_colors = [SuitColor.BLACK, SuitColor.RED]

    self.deck = [] # (List[Card]) The deck of the Klondike Game
    for suit in self.suits:
      for value in self.values:
        self.deck.append(BasicCard(suit, value))
    
  def get_value(self, card):
    """
    Given a card, this returns the value of the card
    
    Args:
      card (BasicCard): card
    
    Returns:
      Value: value of the card with possibilities from Ace to King
    """
    card_str = str(card)

    if (len(card_str) == 2):
      for value in self.values:
        if str(value) == card_str[0:1]:
          return value
    
    return Value.TEN

  def get_suit(self, card):
    """
    Given a card, this returns the suit of the card
    
    Args:
      card (BasicCard): card
      
    Returns:
      Suit: suit of the card with possibilies of Clubs, Diamonds, Spades, or Hearts
    """
    card_str = str(card)
    suit_char = card_str[len(card_str) - 1]

    for suit in self.suits:
      if suit == suit_char:
        return suit
    
  def get_suit_color(self, card):
    """
    Given a card, this returns the suit color of the card
    
    Args:
      card (BasicCard): card
      
    Returns:
      SuitColor: suit color of the card with possibilies of Black or Red
    """
    card_str = str(card)
    suit_char = card_str[len(card_str) - 1]

    if (suit_char.equals(Suit.CLUBS) or suit_char.equals(Suit.SPADES)):
      return SuitColor.BLACK
    else:
      return SuitColor.RED 
  
  def get_deck(self):
    """
    Return a valid and complete deck of cards for a game of Klondike.
    There is no restriction imposed on the ordering of these cards in the deck.
    The validity of the deck is determined by the rules of the specific game in
    the classes implementing this interface.  This method may be called as often
    as desired.

    Returns:
      List[BasicCard]: A list of BasicCards
    """
    deckCopy = []
    for card in self.deck:
      deckCopy.append(BasicCard(card.suit, card.value))
    
    return deckCopy

  def can_move_card_to_foundation(self, card, foundation_pile):
    """
    Determines if you can move the given card to the foundation pile. You can move the given card to the foundation pile if the top of the card on the foundation pile is one greater value than the given card, and of the same suit. You can only move an ace of any suit onto an empty foundation pile.
    
    Args:
      card (BasicCard): the card we're moving onto the foundation pile
      foundation_pile (int): the index of the foundation pile, 0-index from the left
    
    Retuns:
      boolean: True if you can move the card onto the foundation pile, false if you cannot
    
    Raises:
      ValueError: if any of the inputs are null or the index is invalid
    """

    if card == None or foundation_pile == None or foundation_pile < 0 or foundation_pile >= len(self.foundation):
      raise ValueError()
    
    dest_foundation_stack = self.foundation[foundation_pile]

    if (len(dest_foundation_stack) == 0):
      return (self.get_value(card)== Value.ACE)
    else:
      if (self.get_value(card) == Value.ACE):
        return False
      
    dest_card = dest_foundation_stack[-1]
    dest_suit = Suit.CLUBS
    for suit in self.suits:
      if self.get_suit(card) == suit:
        dest_suit = suit
    
    dest_value = Value.ACE
    for value in self.values:
      if self.get_value(card).before_value() == (value):
        dest_value = value
    
    return self.get_value(dest_card) == (dest_value) and self.get_suit(dest_card) == (dest_suit)

  def can_move_card_to_cascade(self, card, dest_pile):
    """
    Determines if you can move the given card to the destination cascade pile. You can move the given card to the cascade pile if the top of the card on the cascade pile is one greater value than th given card, and the opposite suit color. You can only move the highest value card in the deck of cards onto an empty cascade pile.
    
    Args:
      card (BasicCard): the card we're moving onto the cascade pile
      dest_pile (int): the index of the cascade pile 0-index from the left
    
    Returns:
      boolean: True if you can move the card onto the cascade pile, false if you cannot
    
    Raises:
      ValueError: if any of the elements are null or if the destination pile index invalid
    """
    print('here')
    if card == None or dest_pile == None or dest_pile < 0 or dest_pile >= len(self.cascade):
      print('here?')
      raise ValueError()
    
    dest_cascade_stack = self.cascade[dest_pile]

    if dest_cascade_stack.size() == 0:
      return self.get_value(card) == (self.highest_value)
    else:
      if self.get_value(card) == (self.highest_value):
        return False
    
    dest_card = dest_cascade_stack.view_card_at(1)
    dest_suit_color = SuitColor.BLACK
    for sc in self.suit_colors:
      if not (self.get_suit(card) == (sc)):
        print("found suit: " + str(sc))
        dest_suit_color = sc
        break
    
    dest_value = Value.ACE
    for value in self.values:
      if (self.get_value(card).after_value() == (value)):
        print("found value: " + str(value))
        dest_value = value
        break
    
    print(dest_value)
    print(dest_suit_color)
    print('result: ' + str(self.get_value(dest_card) == (dest_value) and self.get_suit_color(dest_card) == (dest_suit_color)))
    
    return self.get_value(dest_card) == (dest_value) and self.get_suit_color(dest_card) == (dest_suit_color)
    
  
  def start_game(self, deck, shuffle, num_piles, num_draw):
    """
    Deal a new game of Klondike.
    The cards to be used and their order are specified by the the given deck,
    unless the {@code shuffle} parameter indicates the order should be ignored.
    This method first verifies that the deck is valid. It deals cards in rows
    (left-to-right, top-to-bottom) into the characteristic cascade shape
    with the specified number of rows, followed by (at most) the specified number of draw cards. When {@code shuffle} is {@code false}, the {@code deck} must be used in order and the 0th card in {@code deck} is used as the first card dealt.
    There will be as many foundation piles as there are Aces in the deck.

    A valid deck must consist cards that can be grouped into equal-length,
    consecutive runs of cards (each one starting at an Ace, and each of a single
    suit.
    
    This method should have no side effects other than configuring this model
    instance, and should work for any valid arguments.

    Args:
      deck (List[BasicCard]): A list of cards to play Klondike with
      shuffle (boolean): Flag for whether or not we should shuffle the deck of cards
      num_piles (int): Number of cascade piles
      num_draw (int): Number of visible draw cards

    Raises:
      RuntimeError: If the game has already started
      ValueError: If the deck is null or invalid, a full cascade cannot be dealt with the given sizes, or another input is invalid
    """
    if (deck == None or len(deck) == 0):
      raise ValueError()

    copy_deck = []
    for card in deck:
      if card == None:
        raise ValueError()
      
      copy_deck.append(BasicCard(card.suit, card.value))

    if num_piles < 1:
      raise ValueError()
    
    if num_draw < 1:
      raise ValueError()
    
    deck_separated_by_runs = []
    club_runs = []
    diamonds_runs = []
    hearts_runs = []
    spades_runs = []

    for card in copy_deck:
      if (self.get_suit(card) == Suit.CLUBS):
        club_runs.append(self.get_value(card).to_int())
      elif (self.get_suit(card) == Suit.SPADES):
        spades_runs.append(self.get_value(card).to_int())
      elif (self.get_suit(card) == Suit.DIAMONDS):
        diamonds_runs.append(self.get_value(card).to_int())
      elif (self.get_suit(card) == Suit.HEARTS):
        hearts_runs.append(self.get_value(card).to_int())
    
    deck_separated_by_runs.append(club_runs)
    deck_separated_by_runs.append(diamonds_runs)
    deck_separated_by_runs.append(hearts_runs)
    deck_separated_by_runs.append(spades_runs)

    for suit in deck_separated_by_runs:
      suit.sort()
    
    for suit in deck_separated_by_runs:
      num_of_values = 0
      value_counter = 0
      value_ref = 1

      for value_int in suit:
        if value_int == (Value.ACE.to_int()) and value_ref == 1:
          num_of_values += 1
        else:
          if value_int - 1 == value_ref:
            value_counter = 1
            value_ref += 1 
          elif value_int == value_ref:
            value_Counter += 1
          else:
            if value_counter != num_of_values or num_of_values == 0:
              raise ValueError()
            value_ref += 1
    
    self.highest_value = 0 
    for suit in deck_separated_by_runs:
      if self.highest_value == 0 and len(suit) > 0:
        self.highest_value = suit[len(suit) - 1]
      elif len(suit) > 0 and self.highest_value != suit[len(suit) - 1]:
        raise ValueError()
    
    num_cards_for_cascade = ((num_piles + 1) * (num_piles)) // 2
    if (num_cards_for_cascade > len(copy_deck)):
      raise ValueError()
    
    num_foundation_piles = 0
    for card in copy_deck:
      if self.get_value(card) == Value.ACE:
        num_foundation_piles += 1

    if shuffle == True:
      random.shuffle(copy_deck)

    # foundation pile
    self.foundation = [[] for _ in range(num_foundation_piles)]

    deck_index = 0
    for i in range(num_piles):
      self.cascade.append(CascadePile())

    for start_pile_index in range(num_piles):
      for i in range(start_pile_index, num_piles):
        if i == start_pile_index:
          self.cascade[i].add_visible_card(copy_deck[deck_index])
        else:
          self.cascade[i].add_invisible_card(copy_deck[deck_index])
        deck_index += 1

    if deck_index == len(copy_deck) - 1:
      self.draw_pile = DrawPile([], num_draw)
    else:
      self.draw_pile = DrawPile(copy_deck[deck_index:], num_draw)
    
    self.deck = deck
    self.num_draw = num_draw
    self.started = True

  def move_pile(self, src_pile, num_cards, dest_pile):
    """
    Moves the requested number of cards from the source pile to the destination pile, if allowable by the rules of the game.

    Args:
      src_pile (int): 0-based index (from the left) of the cascade pile to be moved
      num_cards (int): how many cards to be moved from that cascade pile
      dest_pile (int): 0-based index (from the left) of the destination cascade pile for the moved cascade pile
    
    Raises:
      RuntimeError: If the game hasn't been started yet, or if the move is not allowable based on the rules of Klondike.
      ValueError: If either pile number is invalid, if the pile numbers are the same, or there are not enough cards to move from the src_pile to the dest_pile.
    """
    if not self.started:
      raise RuntimeError()
    
    if (src_pile == dest_pile) or (src_pile < 0) or (dest_pile < 0) or (src_pile > len(self.cascade)) or (dest_pile > len(self.cascade)):
      raise ValueError()
    
    src_cascade_pile = self.cascade[src_pile]
    if (src_cascade_pile.size()) < num_cards:
      raise ValueError()
    
    dest_cascade_pile = self.cascade[dest_pile]
    top_card = src_cascade_pile.view_card_at(num_cards)
    can_move = self.can_move_card_to_cascade(top_card, dest_pile)

    if can_move:
      moving_pile = src_cascade_pile.remove_visible_cards(num_cards)
      dest_cascade_pile.add_visible_Cards(moving_pile)
    else:
      raise RuntimeError()

  def move_draw(self, dest_pile):
    """
    Moves the topmost draw-card to the destination pile. If no draw cards remain, reveal the next available draw cards.

    Args:
      dest_pile (int): 0-based index from the left of the destination cascade pile for the card
    
    Raises:
      RuntimeError: If the game hasn't been started yet or if there are no more draw cards, or if the move is not allowable.
      ValueError: If the destination pile number is invalid.
    """
    if not self.started:
      raise RuntimeError()
    
    if (dest_pile < 0) or (len(self.cascade) <= dest_pile):
      raise ValueError()
    
    if (self.draw_pile.get_num_draw() == 0):
      raise RuntimeError()
    
    src_cascade_pile = self.cascade[dest_pile]
    card = self.draw_pile.view_draw()

    can_move = self.can_move_card_to_cascade(card, dest_pile)

    if can_move:
      moving_card = self.draw_pile.draw()
      src_cascade_pile.add_visible_cards(moving_card)
    else:
      raise RuntimeError()

  def move_to_foundation(self, src_pile, foundation_pile):
    """
    Move the top cards of the given pile to the requested foundation pile.

    Args:
      src_pile (int): 0-based index (from the left) of the pile to move a card
      foundation_pile (int): 0-based index (from the left) of the foundation pile to place the card

    Raises:
      RuntimeError: ifthe game hasn't been started yet or if the source pile is empty or if the move is not allowed by the rules.
      ValueError: If either pile number is invalid.
    """
    if not self.started:
      raise RuntimeError()
    
    if (src_pile < 0) or foundation_pile < 0 or src_pile >= len(self.cascade) or foundation_pile >= len(self.foundation):
      raise ValueError()
    
    src_cascade_pile = self.cascade[src_pile]
    dest_foundation_stack = self.foundation[foundation_pile]
    card = src_cascade_pile.view_card_at(1)

    can_move = self.can_move_card_to_foundation(card, foundation_pile)

    if can_move:
      moving_card = src_cascade_pile.remove_visible_cards(1)[0]
      dest_foundation_stack.append(moving_card)
    else:
      raise RuntimeError()

  def move_draw_to_foundation(self, foundation_pile):
    """
    Moves the top most draw card to a foundation pile.

    Args:
      foundation_pile (int): 0-based index from the left of the foundation pile to place the card.

    Raises:
      RuntimeError: If the game hasn't been started yet or if there are no more draw cards or if the move is not allowable.
      ValueError: If the foundation pile number is invalid.
    """
    if not self.started:
      raise RuntimeError()
    
    if (foundation_pile < 0) or (foundation_pile >= len(self.foundation)):
      raise ValueError()
    
    view_of_draw_card = self.draw_pile.view_draw()
    dest_foundation_pile = self.foundation[foundation_pile]
    can_move = self.can_move_card_to_foundation(view_of_draw_card, foundation_pile)

    if can_move:
      print("entered can move")
      moving_card = self.draw_pile.draw()
      print("drawed")
      dest_foundation_pile.append(moving_card)
      print("appended")
    else:
      raise RuntimeError()

  def discard_draw(self):
    """
    Discards the topmost draw-card

    Raises:
      RuntimeError: If the game hasn't been started yet or if the move is not allowable.
    """
    if not self.started:
      raise RuntimeError()
    
    self.draw_pile.discard_draw()

  def get_num_rows(self):
    """
    Returns the number of rows currently in the game.
    
    Returns:
      int: number of piles
    
    Raises:
      RuntimeError: If the game hasn't been started yet
    """
    if not self.started:
      raise RuntimeError()
    
    max_pile_height = 0
    for cp in self.cascade:
      if len(cp) > max_pile_height:
        max_pile_height = len(cp)

    return max_pile_height

  def get_num_piles(self):
    """
    Returns the number of piles for this game.

    Returns:
      int: number of piles

    Raises:
      RuntimeError: If the game hasn't been started yet
    """
    if not self.started:
      raise RuntimeError()
    
    return len(self.cascade)

  def get_num_draw(self):
    """
    Returns the maximum number of visible cards in the draw pile

    Returns:
      int: number of visible cards in the draw pile
    
    Raises:
      RuntimeError: If the game hasn't been started yet
    """
    if not self.started:
      raise RuntimeError()
    
    return self.num_draw
  
  def is_game_over(self):
    """
    Signals if the game is over or not. A game is over if there are no more possible moves to be made, or draw cards to be used (or discards).
    
    Returns:
      boolean: True if the game is over, false otherwise
    
    Raises:
      RuntimeError: If the game hasn't been started yet
    """
    if not self.started:
      raise RuntimeError()
    
    if (self.draw_pile.can_discard_draw()):
      return False
    
    num_foundation_piles = self.get_num_foundation()
    num_cascade_piles = self.get_num_piles()

    draw_cards = self.get_draw_cards()
    if (len(draw_cards) != 0):
      draw_card = draw_cards[0]

      for i in range(0, num_cascade_piles):
        if (self.can_move_card_to_cascade(draw_card, i)):
          return False
      
      for i in range (0, num_foundation_piles):
        if (self.can_move_card_to_foundation(draw_card, i)):
          return False
        
    for i in range(0, num_cascade_piles):
      for k in range(0, i):
        moving_card = None
        if (self.is_card_visible(i, k)):
          moving_card = self.get_card_at(i, k)
        else:
          break

        for n in range(0, num_cascade_piles):
          if (n != i):
            if (self.can_move_card_to_cascade(moving_card, n)):
              return False 
        
        for n in range(0, num_foundation_piles):
          if (self.can_move_card_to_foundation(moving_card, n)):
            return False
    
    return True

  def get_score(self):
    """
    Return the current score, which is the sum of the values of the topmost cards in the foundation piles.

    Returns:
      int: The score
    
    Raises:
      RuntimeError: If the game hasn't been started yet
    """
    if not self.started:
      raise RuntimeError()
    
    score = 0
    for fd in self.foundation:
      if len(fd) == 0:
        break

      value = str(fd[len(fd) - 1])[0:1]
      if value == "A":
        score += 1
      elif value == "2":
        score += 2
      elif value == "3":
        score += 3
      elif value == "4":
        score += 4
      elif value == "5":
        score += 5
      elif value == "6":
        score += 6
      elif value == "7":
        score += 7
      elif value == "8":
        score += 8
      elif value == "9":
        score += 9
      elif value == "10":
        score += 10
      elif value == "J":
        score += 11
      elif value == "Q":
        score += 12
      elif value == "K":
        score += 13
      
    return score

  def get_pile_height(self, pile_num):
    """
    Returns the number of cards in the specificed casade pile.

    Args:
      pile_num (int): the 0-based index from the left of the pile

    Returns:
      int: the number of cards in the specified pile
    
    Raises:
      RuntimeError: If the game hasn't been started yet
      ValueError: If the pile number is invalid
    """
    if not self.started:
      raise RuntimeError()
    
    if (pile_num < 0 or pile_num >= len(self.cascade)):
      raise ValueError()
    
    src = self.cascade[pile_num]
    return src.size()

  def is_card_visible(self, pile_num, card):
    """
    Returns whether of not the card at the specificed coordinates is face-up or not.

    Args:
      pile_num (int): cascade pile column of the desired card (0-indexed from the left)
      card (int): row of the desired card (0-indexed from the top)

    Returns:
      boolean: true if the card is face up or false if its not
    
    Raises:
      RuntimeError: If the game hasn't been started yet
      ValueError: If the coordinates are invalid
    """
    if not self.started:
      raise RuntimeError()
    
    if (pile_num < 0 or pile_num >= len(self.cascade) or card < 0):
      raise ValueError()
    
    src = self.cascade[pile_num]
    return src.is_card_visible(card)

  def get_card_at(self, location, posn):
    """
    Returns the card at the specified coordinates, if its visible, at a location, either the cascade pile or the foundation piles.

    Args:
      location (boolean): True if the coordinates point to the cascade pile where the coordinates will have an (x,y) combination where the x points to the cascade pile 0-indexed from the left, and the y will point to the row 0-indexed from the top or false if the coordinates point to the foundation pile, with it just being a single int
      posn (Union[int, (int, int)]): Coordinates of the card, as described above

    Raises:
      RuntimeError: If the game hasn't been started yet
      ValueError: If the coordinates are invalid or if the coordinate type does not coorespond correctly with the location flag
    """
    if not self.started:
      raise RuntimeError()
    
    if (location): # if we're looking at cascade pile
      if (len(posn) != 2):
        raise ValueError()
      
      pile_num = posn[0]
      card = posn[1]

      if (pile_num < 0 or pile_num >= len(self.cascade) or card < 0):
        raise ValueError()
      
      src = self.cascade[pile_num]
      return src.view_card_at(src.size() - card)
    
    else: # if we're looking at foundation pile
      foundation_pile = posn

      if (foundation_pile < 0 or foundation_pile >= len(self.foundation)):
        raise ValueError()
      
      dest_foundation = self.foundation[foundation_pile]
      if (len(dest_foundation) == 0):
        return None
      
      card = dest_foundation[len(dest_foundation) - 1]
      return BasicCard(card.suit, card.value)

  def get_draw_cards(self):
    """
    Returns the currently available draw cards. The maximum number of draw cards is defined at the gstart of the game. There may be fewer draw cards, if cards have been removed and there are no more cards left in the deck.

    Returns:
      List[Card]: ordered list of available draw cards (i.e. first element of this list is the first one to be drawn)

    Raises:
      RuntimeError: If the game hasn't been started yet
    """
    if not self.started:
      raise RuntimeError()

    return self.draw_pile.view_draw_cards() 

  def get_num_foundation(self):
    """
    Return the number of foundation piles in the game.

    Returns:
      int: number of foundation piles

    Raises:
      RuntimeError: If the game hasn't been started yet
    """
    if not self.started:
      raise RuntimeError()
    
    return len(self.foundation)