import unittest
from divisible_numbers import get_divisible_by

class TestDivisibleNumbers(unittest.TestCase):
    def test_get_divisible_by(self):
        self.assertEqual(get_divisible_by(10, 1, 30), [10, 20, 30])
        self.assertEqual(get_divisible_by(7, 1, 20), [7, 14])
        self.assertEqual(get_divisible_by(50, 1, 20), [])

if __name__ == "__main__":
    unittest.main()
