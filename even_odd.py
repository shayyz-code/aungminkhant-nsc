import argparse

def check_even_odd(n: int) -> str:
    if n % 2 == 0:
        return "even"
    else:
        return "odd"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Check if a number is even or odd.")
    parser.add_argument("numbers", type=int, nargs="+", help="One or more numbers to check.")
    args = parser.parse_args()

    for num in args.numbers:
        result = check_even_odd(num)
        print(f"{num} is {result}.")
