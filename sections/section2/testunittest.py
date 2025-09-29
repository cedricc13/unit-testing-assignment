import unittest
from code.my_calculations import Calculations

class TestCalculations(unittest.TestCase):
    def test_get_sum(self):
        calculations = Calculations(1, 2)
        self.assertEqual(calculations.get_sum(), 3, 'The sum is wrong')

if __name__ == "__main__":
    unittest.main()