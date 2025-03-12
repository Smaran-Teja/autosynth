class UNOCard:
  def __init__(self, color, name):
    self.color = color
    self.name = name

class UNOGame:
  def initialDeck():
    colors = ["red", "blue", "green", "yellow"]
    numbers = list(range(1, 10))
    actions = ["skip", "reverse", "draw two"]
    deck = []

    for color in colors:
        for i in range(2):
            deck.append(UNOCard(color, '1'))  # Adding two '1' cards

        for number in numbers[1:]:
            deck.append(UNOCard(color, str(number)))
            deck.append(UNOCard(color, str(number)))

        for action in actions:
            deck.append(UNOCard(color, action))
            deck.append(UNOCard(color, action))

    return deck
  def __init__(self, players):
    self.players = players
    self.deck = UNOGame.initialDeck()
print(UNOGame.initialDeck()[0].color)