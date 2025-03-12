from synth.examples.projects.finance.buy_algorithms_interface import BuyAlgorithmsInterface
import numpy as np
import doctest

class MovingAverageCrossover(BuyAlgorithmsInterface):
  """
  Represents the Moving Average Crossover Strategy on creating a buy signal for a certain stock
  """
  def __init__(self, short_window, long_window):
    self.stock_history = None # [int] (stock history of a single Stock)
    self.short_window = short_window # int
    self.long_window = long_window # int
  
  def set_stock(self, stock_history):
    """
    Sets this algorithm to be applied to a certain stock
    """
    self.stock_history = stock_history

  def calculate_moving_average(self, window):
    """
    Gets the simple moving average for the stock history for a specified window size.
    """
    if self.stock_history == None:
      raise ValueError("Stock history is not set for this Algorithm yet")

    convolution_kernel = np.ones(window)/window
    moving_avg = np.convolve(self.stock_history, convolution_kernel, mode='valid')

    if len(moving_avg) == 0:
      raise ValueError("Window is too big for the stock history")
    else:
      return moving_avg

  def determine_buy_signals(self):
    """
    Returns the buy signal for this stock history

    >>> mvc = MovingAverageCrossover(2, 5)
    >>> stock = [98.23, 87.28, 85.29, 102.23, 120.23, 140.80, 87.80, 89.90]
    >>> mvc.set_stock(stock)
    >>> mvc.determine_buy_signals()
    False

    """
    if self.stock_history == None:
      raise ValueError("Stock history is not set for this Algorithm yet")
    
    short_moving_avg = self.calculate_moving_average(self.short_window)
    long_moving_avg = self.calculate_moving_average(self.long_window)

    if short_moving_avg[-1] > long_moving_avg[-1]:
        return True  # Buy signal
    else:
        return False  # No buy signal

if __name__ == "__main__":
    doctest.testmod()