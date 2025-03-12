from synth.lib.synthfunc import *
from synth.lib.synthexpect import *
from synth.lib.synthdepend import *
from abc import ABC, abstractmethod

# 1. How does synth handle synthesizing functions that depend on the knowledge of other classes?
# 2. How does synth handle abstract classes and functions?
# 3. How does synth handle recursive?
# 4. Does synth know to create other functions (helper functions) when needed?

class ANode(ABC):
    def __init__(self, next, prev):
        self.next = next
        self.prev = prev
    
    def setNext(self, next):
        """ Sets the next value as the given """
        self.next = next
    
    def setPrev(self, prev):
        """ Set the prev value as the given """
        self.prev = prev

    def size(self, counter):
        """ Recursively travels through the next nodes and counting up the counter """
        return self.next.size(counter + 1)
    
    @abstractmethod
    def remove(self):
        """ Removes this Node from the list by attaching the neighbors to one another """
        pass

    @abstractmethod
    def find(self, pred):
        """ Returns the first ANode that passes the predicate, returning the Sentinel if it comes back to the Sentinel """
        pass

    @abstractmethod
    def findHelp(self, pred):
        """ Helpers to help find the item in the list that passes the predicate """
        pass

class Sentinel(ANode):
    def __init__(self, next, prev):
        self.next = next 
        self.prev = prev 
    
    def size(self, count):
        """ Determines the size of the list """
        if (count == 0):
            return self.next.size(1)
        else:
            return count - 1
    
    def addAtHead(self, data):
        """ Adds element to the head of the list """
        Node(data, self, self.prev)
    
    def removeFromHead(self):
        """ Removes a node from the head """
        return self.next.remove()
    
    def removeFromTail(self):
        """ Removes a node from the tail """
        return self.prev.remove()
    
    def remove(self):
        """ Removes this Sentinel from the list """
        raise RuntimeError("Cannot remove a Sentinel")
    
    def find(self, pred):
        """ Finds the first ANode that passes the predicates. If it comes back to the Sentinel the second time, it will return the Sentinel. """
        return self.next.findHelp(pred)
    
    def findHelp(self, pred):
        """ Helper function for find """
        return self

class Node(ANode):
    def __init__(self, data, next, prev):
        if (prev == None or next == None):
            raise RuntimeError("Can't initialize a node with previous or next node as NULL")
        else:
            self.next = next
            next.setPrev(self)

            self.prev = prev 
            prev.setNext(self)
        self.data = data
    
    def remove(self):
        """ Removes this Node, returning the data """
        self.prev.setNext(self.next)
        self.next.setPrev(self.prev)
        return self.data 
    
    def findHelp(self, pred):
        """ Returns this Node if it passes predicate, otherwise go to the next node """
        if (pred.test(self.data)):
            return self
        else: 
            return self.next.findHelp(pred)

    


class Deque:
    def __init__(self):
        self.header = Sentinel()
    
    def size(self):
        """ Returns the number of ANodes there are in this Deque"""
        return self.header.size(0)

    def addAtHead(self, data):
        """ Adds the data given and inserts it as an ANode at the front of the Deque """
        self.header.addAtHead(data)
    
    def addAtTail(self, data) :
        self.header.addAtTail(data)
      
    def removeFromHead(self):
        """ Removes a node from the front of the Deque and returns the data """
        if (self.size() == 0):
            if (self.size() == 0):
                raise RuntimeError("Tried to remove item from empty list")
            else:
                return self.header.removeFromHead()
            
    def removeFromTail(self):
        """ Removes a node from the tail of the Deque and returns the data """
        if (self.size() == 0):
            raise RuntimeError("Tried to remove item from empty list")
        else:
            return self.header.removeFromTail()
    
    def find(self, pred):
        """ Returns the first node that passes the given predicate """
        return self.header.find(pred)
    
    def removeNode(self, node):
        """ Removes the given node from this Deque """
        node.remove()
    
    