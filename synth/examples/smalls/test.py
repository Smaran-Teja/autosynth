class Decorator:
  def __init__(self, func):
      self.func = func
      print("The class which owns the method is: " + func.__owner_class__)

  def __call__(self, *args, **kwargs):
    return self.func(*args, **kwargs)

class Student:
   @Decorator
   def printName():
      print("Rachel")
