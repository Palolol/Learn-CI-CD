"""Simple calculator module used to practice CI/CD checks in Lesson 1."""


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b
    # --- TRY IT #1 (Break Unit Test) ---
    # Comment out `return a + b` above, uncomment the line below, then run:
    #   python3 scripts/run_ci_check.py
    # Expected: Lint PASSES, Unit Tests FAIL -> MERGE GATE: BLOCKED [X]
    # return a - b


def subtract(a: float, b: float) -> float:
    """Return the difference between two numbers."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient of two numbers. Raises ValueError on division by zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


if __name__ == "__main__":
    # --- TRY IT #2 (Break Lint Check: leftover debug breakpoint) ---
    # Uncomment the line below, then run:
    #   python3 scripts/run_ci_check.py
    # Expected: Lint FAILS immediately -> Unit Tests are skipped (fail-fast!)
    # breakpoint()

    # --- TRY IT #3 (Trigger optional print() lint rule — see scripts/lint_check.py) ---
    # If you also uncomment the print() check in scripts/lint_check.py, this will fail lint!
    print("Calculator Demo (Lesson 1)")
    print(f"2 + 3 = {add(2, 3)}")
    print(f"10 - 4 = {subtract(10, 4)}")
    print(f"6 * 7 = {multiply(6, 7)}")
    print(f"8 / 2 = {divide(8, 2)}")


# --- TRY IT #4 (Add a new feature + test!) ---
# Uncomment `power` below AND uncomment `test_power` in tests/test_calculator.py,
# then run: python3 scripts/run_ci_check.py
# def power(a: float, b: float) -> float:
#     """Return a raised to the power of b."""
#     return a ** b
