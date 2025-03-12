import unittest
import io


class Calculator:
    """A simple calculator class."""
    def add(self, a, b):
        return a + b

    def multiply(self, a, b):
        return a * b

class TestCalculator(unittest.TestCase):
    def setUp(self):
        """Create a Calculator instance before each test."""
        self.calc = Calculator()
    
    '''
    def test_add(self):
        self.assertEqual(self.calc.add(2, 3), 5)
        self.assertEqual(self.calc.add(-1, 1), 0)

    def test_multiply(self):
        self.assertEqual(self.calc.multiply(2, 4), 8)
        self.assertEqual(self.calc.multiply(-1, 5), -5)
    '''

class Random():
    '''
    '''

def random():
    '''
    '''
    print("hi")

# Load tests from the TestCalculator class
suite = unittest.TestLoader().loadTestsFromTestCase(TestCalculator)
#suite2 = unittest.TestLoader().loadTestsFromTestCase(random)
# Run the tests


read = io.StringIO()
unittest.TextTestRunner(stream=read).run(suite)

print(read.getvalue())


#unittest.TextTestRunner().run(suite2)