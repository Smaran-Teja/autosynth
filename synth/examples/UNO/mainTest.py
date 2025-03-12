from hypothesis import given
import hypothesis.strategies as st
from synth.lib.synth import specifies, synth
from synth.lib.synth import synth_start
from synth.lib.synthdepend import synthdepend
import random
class UNOCard:
  def __init__(self, color, name):
    self.color = color
    self.name = name

@synth()
@synthdepend(UNOCard)
class UNOGame:
  def initialDeck():
    """
    Purpose: Creates the intial deck of cards for a game of UNO.
    A deck of uno cards is a list of cards for the each of the four colors 'red', 'blue', 'green', and 'yellow' in that order:
    2 cards of each number 1-9
    2 cards with the name 'skip'
    2 cards with the name 'reverse'
    2 cards with the name 'draw two'.
    All in that order.

    Doctests:
    >>> UNOGame.initialDeck()[0].color
    'red'
    >>> UNOGame.initialDeck()[0].name
    '1'
    >>> UNOGame.initialDeck()[1].color
    'red'
    >>> UNOGame.initialDeck()[1].name
    '1'
    >>> UNOGame.initialDeck()[4].color
    'red'
    >>> UNOGame.initialDeck()[4].name
    '3'
    >>> UNOGame.initialDeck()[50].color
    'green'
    >>> UNOGame.initialDeck()[50].name
    '2'
    >>> UNOGame.initialDeck()[18].color
    'red'
    >>> UNOGame.initialDeck()[18].name
    'skip'
    """
    pass
  
  @synthdepend(initialDeck)
  def shiftUnderCards(self, shouldShuffle = False):
    """
    Purpose: If the amount of cards in the deck is 0, shifts all cards in the pile except the top of the pile into the deck.
    >>> game = UNOGame(9)
    >>> game.startGame(10)
    >>> game.drawCards(0, 5)
    >>> game.shiftUnderCards()
    """

  @synthdepend(initialDeck, shiftUnderCards)
  def drawCards(self, playerIndex, cardNum):
    """
    Purpose: Given this object, the index of the player, and the amount of cards to draw,
    draws the amount of cards and places them in the player's hand, removing them from the deck.
    If the deck runs out of cards, call shiftUnderCards to get more
    Doctests:

    >>> card = UNOGame(5)
    >>> card.drawCards(0, 1)
    >>> card.players[0][0].color
    'red'
    
    >>> card = UNOGame(5)
    >>> card.drawCards(0, 1)
    >>> card.players[0][0].name
    '1'
    
    >>> card = UNOGame(5)
    >>> card.drawCards(0, 1)
    >>> card.deck[1].name
    '2'
    
    >>> card = UNOGame(5)
    >>> card.drawCards(0, 3)
    >>> card.players[0][2].name
    '2'

    >>> card = UNOGame(5)
    >>> card.drawCards(0, 3)
    >>> card.deck[1].name
    '3'
    
    """
    pass
  
  @synthdepend(drawCards)
  def startGame(self, initialHandSize):
    """
    Purpose: Starts this Uno game, have each player draw the given amount of cards,
    then flipping the next card to start as top card on the pile
    Doctests:
    >>> game = UNOGame(5)
    >>> game.startGame(4)
    >>> game.players[0][1].name
    '1'

    >>> game = UNOGame(5)
    >>> game.startGame(4)
    >>> game.players[0][3].name
    '2'
    
    >>> game = UNOGame(5)
    >>> game.startGame(4)
    >>> game.players[1][1].name
    '3'

    >>> game = UNOGame(5)
    >>> game.startGame(4)
    >>> game.players[3][1].name
    '7'
    
    >>> game = UNOGame(5)
    >>> game.startGame(4)
    >>> game.pile[0].name
    'reverse'
    
    >>> game = UNOGame(5)
    >>> game.startGame(4)
    >>> game.pile[0].color
    'red'
    """

  @synthdepend(drawCards, startGame)
  def canPlaceCard(self, playerIndex, cardIndex):
    """
    Purpose: Returns if the given 0-index card can be placed by the 0-index player on the pile
    it should be able to placed if it either has the same name or the same color
    
    Doctests:
    >>> game = UNOGame(5)
    >>> game.startGame(4)
    >>> game.canPlaceCard(0,0)
    True

    >>> game = UNOGame(5)
    >>> game.startGame(4)
    >>> game.players[0][0] = UNOCard('blue', '1')
    >>> game.canPlaceCard(0, 0)
    False
    
    >>> game = UNOGame(5)
    >>> game.startGame(4)
    >>> game.players[0][0] = UNOCard('blue', 'reverse')
    >>> game.canPlaceCard(0, 0)
    True

    """
    
  @synthdepend(initialDeck)
  def __init__(self, numPlayers, shouldShuffle = False):
    self.players = [numPlayers]
    self.pile = []
    if(shouldShuffle):
      self.deck = random.shuffle(UNOGame.initialDeck())
    else:                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 
      self.deck = UNOGame.initialDeck()
    
synth_start(globals())