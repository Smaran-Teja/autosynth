from synth.lib.synthfunc import synthfunc
from synth.lib.synthclass import synthclass
from synth.lib.synthdepend import *

# How to synthesize methods within a class? How to retrieve class information such that it can successfully synth its own methods?

@synthclass
class BTreeNode:
   """A Binary Tree Implementation in Python, with data as integers """
   def __init__(self, data):
      self.l = None
      self.r = None
      self.data = data
   
   def printTree(self):
      """ Prints the binary tree out in order """
      pass

bt = BTreeNode(5)
bt.printTree()

#@synth
#@synthdepend(BTreeNode)
def balanceTreeWithoutMutation(tree, val): 
   """Given a predefined Binary Tree structure and an integer value, create a new BinaryTree"""


#@synth
#@synthdepend(BTreeNode)
def balanceTreeWithMutation(tree, val): 
   """Given a predefined Binary Tree structure and an integer value, mutate in place the existing tree"""
