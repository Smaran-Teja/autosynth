from synth.lib.synth import *
from synth.lib.synthdepend import * 
from dataclasses import dataclass
from typing import List


### Inspired from Logic and Comp 
### Example from Logic and Computation HW2
### (define-struct addexpr [left right])
###; An AddExpression is one of:
###; - Number
###; - (make-addexpr Expression Expression)



@dataclass 
class Expression():
    """ Represents the base class/interface for an AddExpression"""
    pass 
@dataclass
class Number(Expression):
    """ Represents a number value"""
    num :int 

@dataclass
class AddExpression():
    """Represents an addition expression"""
    rhs : Expression
    lhs : Expression 
    


## Representing Instructions: 

## (define-struct push [num])
## ; An Instr is one of:
## ; - 'add
## ; - (make-push Number)


@dataclass 
class Instruction():
    """Base class for an instruction"""
    pass 

@dataclass
class Add(Instruction): 
    """The instruction for adding"""
    pass

@dataclass
class Push(Instruction):
    """Represents a number on the stack of instructions"""
    num : int 


### check-expect (eval (list) I0) (list 1))
### (check-expect (eval (list) I1) (list 2))
### (check-expect (eval (list) I2) (list 4))
### (check-expect (eval (list) (list (make-push 10) 'add)) (list))

@synth
@synthdepend(Expression, Number, AddExpression, Instruction, Add, Push)
def eval():
    """ takes an initial stack and list of instructions and runs them, producing a final stack
    if the instructions are malformed, returns an empty stack; else result will be a stack
    with a single number """
    pass 


@synth 
@synthdepend(Expression, Number, AddExpression, Instruction, Add, Push)
def compile():
    """Given an Expression, return a collection of instructions """
    pass

@synth 
@synthdepend(Expression, Number, AddExpression, Instruction, Add, Push, compile)
def compileProp():
    """ Write a good specification, compile-prop.
        You might want to define a helper function on Expressions to help you write compile-prop."""
    pass 


