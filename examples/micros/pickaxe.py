from synth.lib.synth import synth, synth_start, synthdepend

@synth()
def can_make_pickaxe(inventory):
    """
    Determines if a list of inventory consists of at least 2 "wood" and 3 "stone" elements
    
    >>> can_make_pickaxe(['wood', 'wood', 'stone', 'stone', 'jasdkfla', 'stone'])
    True

    >>> can_make_pickaxe(['wood', 'ashjk', 'stone', 'stone', 'jasdkfla', 'stone'])
    False

    >>> can_make_pickaxe(['wood', 'wood', 'wood', 'stone', 'stone', 'wood'])
    False

    """
    pass 

@synth(num_tries = 3)
@synthdepend(can_make_pickaxe)
def make_pickaxe(inventory):
    """
    Removes 3 "stone" elements and 2 "wood" elements and replaces with a "pickaxe" (at the start of the list), 
    else returns string "cannot make pickaxe with given inventory" if atleast 2 wood and 3 stone elements do not exist
    
    >>> can_make_pickaxe(['wood', 'wood', 'stone', 'stone', 'jasdkfla', 'stone'])
    True

    >>> make_pickaxe(['wood', 'wood', 'stone', 'stone', 'jasdkfla', 'stone'])
    ['pickaxe', 'jasdkfla']

    
    >>> make_pickaxe(['wood', 'ashj', 'stone', 'stone', 'jasdkfle', 'stone'])
    'cannot make pickaxe with given inventory'

    """


synth_start(globals())

