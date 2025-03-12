import random
from inspect import getsource
from importlib import import_module
import synth.lib.query
import math



synth.lib.globals.MOCK_OPENAI =  """```python
def hit(game):
    \"\"\" Deal one card to the player \"\"\"
    player_cards, dealer_cards, deck = game.PLAYER_CARDS, game.DEALER_CARDS, game.DECK

    updated_player_cards = player_cards + (deck[0],)
    updated_deck = deck[1:]

    return BlackjackGame(PLAYER_CARDS=updated_player_cards, DEALER_CARDS=dealer_cards, DECK=updated_deck)
```"""
ex = import_module("synth.test.tests.blackjack_hit_test")
assert ex.hit is not None
