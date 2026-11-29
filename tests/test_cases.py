# Run from the project folder: python tests/test_cases.py
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import calculations as calc
import validation
from expense import Expense

data = [
    Expense(1, "2026-11-01", "Food", 100.0, "lunch"),
    Expense(2, "2026-11-02", "Travel", 250.0, "metro"),
    Expense(3, "2026-11-03", "Food", 200.0, "dinner"),
]


class TestProject(unittest.TestCase):
    def test_total(self):
        self.assertEqual(calc.total_expenses(data), 550)

    def test_total_empty(self):
        self.assertEqual(calc.total_expenses([]), 0)

    def test_remaining(self):
        self.assertEqual(calc.remaining_budget(1000, data), 450)

    def test_remaining_negative(self):
        self.assertEqual(calc.remaining_budget(500, data), -50)

    def test_highest_category(self):
        self.assertEqual(calc.highest_category(data), ("Food", 300.0))

    def test_highest_empty(self):
        self.assertEqual(calc.highest_category([]), (None, 0))

    def test_search(self):
        self.assertEqual(len(calc.search_expenses(data, "food")), 2)

    def test_valid_amount(self):
        self.assertEqual(validation.parse_amount("50.5"), 50.5)

    def test_invalid_amount(self):
        for bad in ["abc", "-5", "0", ""]:
            self.assertIsNone(validation.parse_amount(bad))

    def test_nan_and_inf_rejected(self):
        for bad in ["nan", "inf", "-inf", "1e400"]:
            self.assertIsNone(validation.parse_amount(bad))

    def test_tiny_amount_rejected(self):
        self.assertIsNone(validation.parse_amount("0.001"))

    def test_amount_rounded(self):
        self.assertEqual(validation.parse_amount("10.456"), 10.46)

    def test_total_has_no_float_noise(self):
        two = [Expense(1, "2026-11-01", "Food", 10.1, ""), Expense(2, "2026-11-01", "Food", 20.2, "")]
        self.assertEqual(calc.total_expenses(two), 30.3)
        self.assertEqual(calc.remaining_budget(100, two), 69.7)

    def test_expense_to_row(self):
        self.assertEqual(data[0].to_row(), [1, "2026-11-01", "Food", 100.0, "lunch"])

    def test_expense_matches(self):
        self.assertTrue(data[1].matches("METRO"))
        self.assertFalse(data[1].matches("pizza"))


unittest.main()
