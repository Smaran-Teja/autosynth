from synth.examples.projects.klondike.constants.value import Value
from synth.examples.projects.klondike.constants.suit import Suit
from synth.examples.projects.klondike.constants.suit_color import SuitColor
from synth.examples.projects.klondike.view.basic_klondike_view import KlondikeTextualview


class BasicKlondikeController():
  def __init__(self):
    self.suits = [Suit.CLUBS, Suit.DIAMONDS, Suit.HEARTS, Suit.SPADES]
    self.values = [Value.ACE, Value.TWO, Value.THREE, Value.FOUR, Value.FIVE, Value.SIX, Value.SEVEN, Value.EIGHT, Value.NINE, Value.TEN, Value.JACK, Value.QUEEN, Value.KING]
    self.suit_colors = [SuitColor.BLACK, SuitColor.RED]

  def playGame(self, model, deck, shuffle, num_piles, num_draw):
    if (model == None or deck == None):
      raise ValueError
    
    try:
      model.start_game(deck, shuffle, num_piles, num_draw)
    except ValueError:
      raise RuntimeError
    
    kdt = KlondikeTextualview(model)
    winning_score = self.calculate_winning_score(model, deck)

    while not model.is_game_over() and model.get_score() != winning_score:
      self.transmit_game_state(model, kdt)
      command = input("Move: ").strip()
      
      if (command == "mpp"):
        src_pile_mpp = self.get_valid_input()
        if (src_pile_mpp.lower() == "q"):
          self.quit_game_state(model, kdt)
          return
        num_cards_mpp = self.get_valid_input()
        if (num_cards_mpp.lower() == "q"):
          self.quit_game_state(model, kdt)
          return
        dest_pile_mpp = self.get_valid_input()
        if (dest_pile_mpp.lower() == "q"):
          self.quit_game_state(model, kdt)
          return
        
        self.move_pile(model, int(src_pile_mpp), int(num_cards_mpp), int(dest_pile_mpp))
      elif (command == "md"):
        dest_pile_md = self.get_valid_input()
        if (dest_pile_md.lower() == "q"):
          self.quit_game_state(model, kdt)
          return
        
        self.move_draw(model, int(dest_pile_md))
      elif (command == "mpf"):
        src_pile_mpf = self.get_valid_input()
        if (src_pile_mpf.lower() == "q"):
          self.quit_game_state(model, kdt)
          return
        dest_pile_mpf = self.get_valid_input()
        if (dest_pile_mpf.lower() == "q"):
          self.quit_game_state(model, kdt)
          return
        
        self.move_to_foundation(model, int(src_pile_mpf), int(dest_pile_mpf))
      elif (command == "mdf"):
        dest_pile_mdf = self.get_valid_input()
        if (dest_pile_mdf.lower() == "q"):
          self.quit_game_state(model, kdt)
          return
        
        self.move_draw_to_foundation(model, int(dest_pile_mdf))
      elif (command == "dd"):
        self.discard_draw(model)
      elif (command == "q" or command == "Q"):
        self.quit_game_state(model, kdt)
        return
      else:
        print("Invalid move. Play again. " + "'" + command + "'" + " is an unfamiliar command.")
    
    if (not model.is_game_over() and model.get_score() != winning_score):
      raise RuntimeError
    
    if (model.get_score() == winning_score):
      self.game_over_state(model, kdt, True)
    else:
      self.game_over_state(model, kdt, False)
    
    return 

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

  def get_valid_input(self):
    valid_input = False

    while not valid_input:
      next_input = input()
      try:
        if int(next_input) >= 0:
          return next_input
      except ValueError:
        if (next_input.lower() == "q"):
          return next_input
      
      print("Invalid input. Re-enter a value:")
    
    raise RuntimeError
  
  def calculate_winning_score(self, model, deck):
    num_foundation_piles = model.get_num_foundation()
    highest_value = Value.ACE

    for card in deck:
      if self.get_value(card).value > highest_value.value:
        highest_value = self.get_value(card)
      
    return highest_value.to_int() * num_foundation_piles
  
  def move_pile(self, model, src_pile, num_cards, dest_pile):
    try:
      src_pile -= 1
      dest_pile -= 1
      model.move_pile(src_pile, num_cards, dest_pile)
    except (ValueError, RuntimeError):
      print("Invalid move. Play again.")
  
  def move_draw(self, model, dest_pile):
    try:
      dest_pile -= 1
      model.move_draw(dest_pile)
    except (ValueError, RuntimeError):
      print("Invalid move. Play again.")
    
  def move_to_foundation(self, model, src_pile, dest_foundation_pile):
    try:
      src_pile -= 1
      dest_foundation_pile -= 1
      model.move_to_foundation(src_pile, dest_foundation_pile)
    except (ValueError, RuntimeError):
      print("Invalid move. Play again.")
  
  def move_draw_to_foundation(self, model, dest_foundation_pile):
    try:
      dest_foundation_pile -= 1
      model.move_draw_to_foundation(dest_foundation_pile)
      print("completed?")
    except (ValueError, RuntimeError):
      print("Invalid move. Play again.")
  
  def discard_draw(self, model):
    try:
      model.discard_draw()
    except (ValueError, RuntimeError):
      print("Invalid move. Play again.")
  
  def transmit_game_state(self, model, view):
    print(view.to_string())
    print("\nScore: " + str(model.get_score()))

  def game_over_state(self, model, view, has_won):
    print(view.to_string())

    if has_won:
      print("\n You win!")
    else:
      print("\n Game over. Score: " + model.get_score())
  
  def quit_game_state(self, model, view):
    print("\n Game quit!")
    print("\n State of game when quit:")
    print(view.to_string())