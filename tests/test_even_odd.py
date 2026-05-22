import unittest
from even_odd import check_even_odd

class TestEvenOdd(unittest.TestCase):
    def test_even(self):
        self.assertEqual(check_even_odd(2), "even")
        self.assertEqual(check_even_odd(0), "even")
        self.assertEqual(check_even_odd(-4), "even")
        
    def test_odd(self):
        self.assertEqual(check_even_odd(1), "odd")
        self.assertEqual(check_even_odd(15), "odd")
        self.assertEqual(check_even_odd(-3), "odd")

if __name__ == "__main__":
    unittest.main()
