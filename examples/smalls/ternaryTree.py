from synth.lib.synthfunc import *
from synth.lib.synthdepend import *


class TernaryTreeNode:
   """A Ternary Tree Implementation in Python, with data as integers"""
   def __init__(self, data):
      self.left = None
      self.middle = None
      self.right = None
      self.data = data


@synthfunc
@synthdepend(TernaryTreeNode)
def balanceTreeWithoutMutation(tree, val): 
   """Let the input called tree be a pre-existing Ternary Tree structure and the input val be a integer value, create a new BinaryTree"""
   

@synthfunc
@synthdepend(TernaryTreeNode)
def balanceTreeWithMutation(tree, val): 
   """Let the input called tree be a pre-existing Ternary Tree structure and the input val be a integer value, mutate in place the existing tree"""
