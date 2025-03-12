import io

class KlondikeTextualview():
  """
  Creates a textual view of a KlondikeModel
  """
  def __init__(self, model):
    """
    Creates a textual view

    Args:
      model (KlondikeModel): Klondike game
      app (StringIO): String builder to add the textual view after each move of the Klondike game
    """
    self.model = model
  
  def to_string(self):
    """
    Turns this KlondikeModel into a string representation of the game
    
    Returns:
      String: Textual representation of KlondikeModel
    """
    # draw
    draw_cards_text = "Draw: "
    draw_cards_str = []
    for card in self.model.get_draw_cards():
      draw_cards_str.append(str(card))
    
    draw_cards_text += ", ".join(draw_cards_str)
  
    # foundation
    foundation_cards_text = "Foundation: "
    num_foundation_piles = self.model.get_num_foundation()
    foundation_cards_str = []
    for i in range(0, num_foundation_piles):
      top_card = self.model.get_card_at(False, i)
      if (top_card == None):
        foundation_cards_str.append("<none>")
      else:
        foundation_cards_str.append(str(top_card))
    
    foundation_cards_text += ", ".join(foundation_cards_str)

    # cascade pile
    cascade_pile_text = ""
    num_piles = self.model.get_num_piles()
    cascade_piles_in_rows = []

    highest_pile = 0
    for i in range(0, num_piles):
      if self.model.get_pile_height(i) > highest_pile:
        highest_pile = self.model.get_pile_height(i)

    if highest_pile == 0:
      pass
    else:
      for i in range(0, num_piles):
        cascade_row = []
        for k in range(0, num_piles):
          pile_height = self.model.get_pile_height(k)

          if i == 0 and pile_height == 0:
            cascade_row.append("X")
          elif pile_height <= i:
            cascade_row.append("")
          elif pile_height > i:
            if self.model.is_card_visible(k, i):
                cascade_row.append(str(self.model.get_card_at(True, (k, i))))
            else:
                cascade_row.append("?")

        cascade_piles_in_rows.append(cascade_row)
    
    cascade_piles_rows_text_list = []
    for cpr in cascade_piles_in_rows:
      cascade_piles_rows_text = ""
      for card_str in cpr:
        cascade_piles_rows_text += f"{card_str:3}"
      cascade_piles_rows_text_list.append(cascade_piles_rows_text)
    
    cascade_pile_text += "\n".join(cascade_piles_rows_text_list)

    return draw_cards_text + "\n" + foundation_cards_text + "\n" + cascade_pile_text

  
