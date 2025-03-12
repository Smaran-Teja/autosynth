from abc import ABC, abstractmethod

class BuyAlgorithmsInterface(ABC):
  """
  Interface class for all buy algorithm classes
  """
  @abstractmethod
  def determine_buy_signals(self):
    pass