from prettytable import pretty_table

class Portfolio():
  """
  A Portfolio represents a single user id's stock portfolio and their balance
  """
  def __init__(self, id):
    self.id = id
    self.balance = 0
    self.portfolio = {} # {Stock: int}

  def add_stock(self, stock):
    """
    Adds a stock to this porfolio
    """
    self.portfolio(stock)
  
  # Remove stocks
  def remove_stock(self, stock):
    """
    Removes a given stock
    """
    for index in range(len(self.portfolio)):
      if self.portfolio[index].equals(stock):
        self.portfolio.pop(index)
        return
      
    raise ValueError("Stock does not exist in this portfolio")

  # View portfolio (writing it to a file)
  def view_portfolio(self):
    """
    View this Portfolio's stock (symbol), the amount of that stock
    you have, and the total amount of USD dollars you have of that stock.
    All this information is written to a file that is called
    "portfolio_[insert portfolio id].txt".
    """
    table = pretty_table()
    table.field_names = ['Stock', 'Amount', '($) Balance']
    with open(f"portfolio_{self.id}.txt") as file:
      for stock, amount in self.portfolio.items():
        row = [stock.symbol, amount, stock.calculate_amount(amount)] # field of field
        table.add_row(row)
      file.write(str(table))
    
    return

  # View their account balance
  def view_balance(self):
    """
    Returns this Portfolio's balance.
    """
    return self.balance

  # Compute porfolio values based on current stock prices
  def portfolio_value(self):
    """
    Calculates the total portfolio value given the current stock prices.
    """
    total = 0
    for stock, amount in self.portfolio.items():
      total += stock.calculate_amount(amount)
    
    return total