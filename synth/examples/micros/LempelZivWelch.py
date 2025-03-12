from synth.lib.synth import synth, synth_start
from synth.lib.synthdepend import synthdepend



#Compression

@synth()
def DoubleDictionaryBinary(dictionary):
    """
    Purpose: Given a dictionary of strings to binary,  prepends a 0 to all values

    Doctests: 
    >>> Dict = dict([('A', '00001')])
    >>> DoubleDictionaryBinary(Dict)
    >>> Dict['A']
    '000001'

    >>> Dict = dict([('A', '00001'), ('B', '00010')])
    >>> DoubleDictionaryBinary(Dict)
    >>> Dict['B']
    '000010'

    
    """
@synth()
def CreateASCIIInitialDictionary():
    """
    Purpose: Creates an initial dictionary of capital letters to binary string values
    >>> CreateASCIIInitialDictionary()['A']
    '00001'

    >>> CreateASCIIInitialDictionary()['C']
    '00011'
    
    >>> CreateASCIIInitialDictionary()['Z']
    '11010'
    """

@synth()
def AtCapacity(inputDictionary):
    """
    Purpose: Given a dictionary of strings to binary strings, returns if no other binary strings of the current length can be added. It does not include any binary form of 0
    
    Doctests:
    >>> Dict = dict([('A', '00001'), ('B', '00010')])
    >>> AtCapacity(Dict)
    False

    >>> Dict = dict([])
    >>> AtCapacity(Dict)
    False


    >>> Dict = dict([('A', '1')])
    >>> AtCapacity(Dict)
    True

    
    >>> Dict = dict([('A', '01'), ('B', '10'), ('C', '11')])
    >>> AtCapacity(Dict)
    True

    >>> Dict = dict([('A', '01'), ('B', '10')])
    >>> AtCapacity(Dict)
    False
    """

@synth()
def ConvertToBinary(conversion, length):
    """
    Purpose: Given an integer and character length, returns its binary representations
    Doctests:

    >>> ConvertToBinary(1, 1)
    '1'
    >>> ConvertToBinary(2, 6)
    '000010'
    >>> ConvertToBinary(5, 6)
    '000101'
    """


@synth()
@synthdepend(DoubleDictionaryBinary, CreateASCIIInitialDictionary, AtCapacity, ConvertToBinary)
def LempelZivWelchCompression(inputString):
    """ 
    Purpose: Given an input string of A-Z letters, returns the string as compressed by the Lempel Ziv Welch Algorithm

    Doctests:

    >>> LempelZivWelchCompression('A')
    '00001'

    >>> LempelZivWelchCompression('B')
    '00010'

    >>> LempelZivWelchCompression('CH')
    '0001101000'

    >>> LempelZivWelchCompression('CHCH')
    '000110100011011'
    
    >>> LempelZivWelchCompression('CHCHCHCHCHAN')
    '0001101000110111110111100010000000101110'

    >>> LempelZivWelchCompression('QWERTYUIOPASDFGHJKLZXCVBNMQWERTYUIOPASDFGHJKLZXCVBNMQWERTYUIOPASDFGHJKLZXCVBNMQWERTYUIOPASDFGHJKLZXCVBNMQWERTYUIOPASDFGHJKKLZXCVBNM')
    '1000110111001011001010100110011010101001011111000000001100110010000110001110100001010010110110011010110000001110110000100111001101110111110111111101010100101111100000000110011001000011000111010000101001011011001101011000000111011000010011100110111011111011111110101010010111110000000011001100100001100011101000010100101101100110101100000011101100001001110011011101111101111111010101001011111000000001100110010000110001110100001010010110110011010110000001110110000100111001101110111110111111101010100101111100000000110011001000011000111010000101001011010110110011010110000001110110000100111001101'
    
    """
synth_start(globals())

