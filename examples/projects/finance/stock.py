class Stock():
  """
  A Stock holds information about a company's stock including their stock symbol, company name, current price and historical price data.
  """
  def __init__(self, symbol, name, curr_price, hist_price):
    self.valid_stock_symbol(symbol)
    self.symbol = symbol

    self.valid_money(curr_price, hist_price)
    self.name = name 
    self.curr_price = curr_price
    self.hist_price = hist_price
  
  def valid_money(self, *args):
    """
    Checks if all the given integers are formatted as valid numbers
    (XX.XX)
    """
    for arg in args:
      # check
      pass
    pass 
  
  def valid_stock_symbol(self, sym):
    """
    Checks if the given symbol string is a valid stock symbol by checking if
    they are 1-4 characters long with only letters or numbers
    """
    pass

  def update_price(self, new_price):
    """
    Updates this Stock's price
    """
    self.hist_price.append(self.price)
    self.price = new_price

  def retrieve_history(self):
    """
    Retrieve historical price data
    """
    return self.hist_price

  def equals(self, stock):
    """
    Determines if this Stock is the same as the given Stock
    by comparing their stock symbol
    """
    return stock.symbol == self.symbol
  
  def calculate_amount(self, amount):
    """
    Calculates how much money it would take to buy the current stock at
    it's current price with the given amount
    """
    return amount * self.curr_price
  
  def get_signals_using(self, alg):
    """
    Creates a signal which is a True or False indicating whether or not to buy this stock at its current price based on a given buy algorithm
    """
    alg.set_stock(self.hist_price)
    return alg.determine_buy_signals
  