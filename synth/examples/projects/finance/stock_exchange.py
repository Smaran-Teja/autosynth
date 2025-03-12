import Portfolio
import Stock

class StockExchange():
  """
  A StockExchange is a stock exchange defined by their name, their users that buy/sell on this stock exchange, and a listing of all their current stocks
  """
  def __init__(self, name, users, current_stocks):
    self.name = name
    self.users = users # {id: Portfolio}
    self.current_stocks = current_stocks # [Stock]

  # add unique id users
  def add_user(self, user):
    """
    Add unique users
    """
    id = hash(user)
    for id in self.users:
      raise ValueError("User is not unique")
    else:
      self.users[id] = Portfolio(id)

  # update stocks with new price
  def add_stock(self, stock):
    """
    Add a new stock
    """
    for s in self.current_stocks:
      if s.equals(stock):
        raise ValueError("Stock already exists")
    
    self.currentStocks.add(stock)

  # update a current stock price
  def update_stock(self, stock, new_price):
    """
    Updates current stock price with new price
    """
    for s in self.current_stocks:
      if s == stock or s.equals(stock):
        stock.update_price(new_price)
  
  # gets buy/sell/hold signals for each stock given a trading algorithm
  # returns an dictionary {stock symbol: signals}
  def get_signals_using(self, alg):
    """
    Returns a dictionary of stocks and their buy signals for each stock on the stock exchange
    """
    info = {}
    for stock in self.current_stocks:
      info[stock.symbol] = stock.get_signals_using(alg)
    
    return info