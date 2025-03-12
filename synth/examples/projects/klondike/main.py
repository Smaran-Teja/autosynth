# main class to run examples

from synth.examples.projects.klondike.controller.basic_klondike_controller import BasicKlondikeController
from synth.examples.projects.klondike.model.basic_klondike import BasicKlondike
from synth.examples.projects.klondike.view.basic_klondike_view import KlondikeTextualview


if __name__ == "__main__":
  game = BasicKlondike()
  view = KlondikeTextualview(game)
  deck = game.get_deck()

  ace_of_hearts = None
  for card in deck:
    if str(card) == "A♠":
      ace_of_hearts = card
      deck.remove(card)
    
  print(ace_of_hearts)
  deck.insert(6, ace_of_hearts)
  print(len(deck))

  controller = BasicKlondikeController()

  controller.playGame(game, deck, True, 5, 2)
  