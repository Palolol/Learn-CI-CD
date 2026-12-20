"""Unit tests for app.calculator.

Run locally with:
    python3 -m unittest discover -s tests -v
"""

import unittest
import sys
from pathlib import Path

# Add lab root to sys.path so `from app import calculator` always works
LAB_ROOT = Path(__file__).resolve().parent.parent
if str(LAB_ROOT) not in sys.path:
    sys.path.insert(0, str(LAB_ROOT))

from app import calculator


class TestCalculator(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(calculator.add(2, 3), 5)
        self.assertEqual(calculator.add(-1, 1), 0)

    def test_subtract(self) -> None:
        self.assertEqual(calculator.subtract(10, 4), 6)
        self.assertEqual(calculator.subtract(3, 5), -2)

    def test_multiply(self) -> None:
        self.assertEqual(calculator.multiply(6, 7), 42)
        self.assertEqual(calculator.multiply(5, 0), 0)

    def test_divide(self) -> None:
        self.assertEqual(calculator.divide(8, 2), 4)
        self.assertAlmostEqual(calculator.divide(7, 2), 3.5)

    def test_divide_by_zero(self) -> None:
        with self.assertRaises(ValueError):
            calculator.divide(5, 0)

    # --- TRY IT #4 (Pair with `power` in app/calculator.py) ---
    # Uncomment this test AND `power()` in app/calculator.py, then run:
    #   python3 scripts/run_ci_check.py
    # Notice what happens if you uncomment ONLY this test without `power()`!
    # def test_power(self) -> None:
    #     self.assertEqual(calculator.power(2, 3), 8)
    #     self.assertEqual(calculator.power(5, 0), 1)

    # --- TRY IT #5 (Watch a failing test block the Merge Gate) ---
    # Uncomment the test below and run:
    #   python3 scripts/run_ci_check.py
    # Expected: FAIL (2 + 2 != 5) -> MERGE GATE: BLOCKED [X]
    # def test_intentional_fail(self) -> None:
    #     self.assertEqual(calculator.add(2, 2), 5)


if __name__ == "__main__":
    unittest.main()
