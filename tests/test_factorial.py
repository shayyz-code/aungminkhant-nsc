import unittest
from factorial import factorial

class TestFactorial(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(factorial(5), 120)
        self.assertEqual(factorial(3), 6)
        
    def test_zero(self):
        self.assertEqual(factorial(0), 1)
        
    def test_negative(self):
        self.assertIsNone(factorial(-1))
        self.assertIsNone(factorial(-10))

if __name__ == "__main__":
    unittest.main()
