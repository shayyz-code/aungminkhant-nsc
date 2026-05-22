import argparse

from typing import Optional

def factorial(n: int) -> Optional[int]:
    if n < 0:
        return None
    elif n == 0:
        return 1
    else:
        result = 1
        for i in range(1, n + 1):
            result *= i
        return result

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Calculate the factorial of a number.")
    parser.add_argument("number", type=int, help="The number to calculate the factorial of.")
    args = parser.parse_args()

    res = factorial(args.number)
    if res is None:
        print("Factorial is not defined for negative numbers.")
    else:
        print(f"The factorial of {args.number} is {res}")
