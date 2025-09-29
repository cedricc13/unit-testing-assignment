import unittest
from code.my_calculations import Calculations

class TestCalculations(unittest.TestCase):
    @unittest.skip("Skipping this test")
    def not_test_get_sum(self):
        calculations = Calculations(1, 2)
        self.assertEqual(calculations.get_sum(), 3, 'The sum is wrong')

    def test_get_difference(self):
        calculations = Calculations(1, 2)
        self.assertEqual(calculations.get_difference(), -1, 'The difference is wrong')

    def test_get_product(self):
        calculations = Calculations(1, 2)
        self.assertEqual(calculations.get_product(), 2, 'The product is wrong')
    
    def test_get_quotient(self):
        calculations = Calculations(1, 2)
        self.assertEqual(calculations.get_quotient(), 0.5, 'The quotient is wrong')

if __name__ == "__main__":
    unittest.main()