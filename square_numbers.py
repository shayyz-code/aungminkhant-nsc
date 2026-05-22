import argparse

def print_squares(start: int, end: int) -> None:
    print(f"Square numbers from {start} to {end}:")
    for num in range(start, end + 1):
        print(f"{num}^2 = {num**2}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Print squares of numbers in a range.")
    parser.add_argument("--start", type=int, default=2, help="Start of range (default: 2)")
    parser.add_argument("--end", type=int, default=100, help="End of range (default: 100)")
    args = parser.parse_args()
    
    print_squares(args.start, args.end)
