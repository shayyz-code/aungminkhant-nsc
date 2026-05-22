import argparse

from typing import List

def get_divisible_by(n: int, start: int, end: int) -> List[int]:
    return [num for num in range(start, end + 1) if num % n == 0]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Find numbers in a range divisible by multiple divisors.")
    parser.add_argument("--start", type=int, default=1, help="Start of range (default: 1)")
    parser.add_argument("--end", type=int, default=100, help="End of range (default: 100)")
    parser.add_argument("divisors", type=int, nargs="*", default=[3, 6, 7], help="Divisors to check (default: 3 6 7)")
    
    args = parser.parse_args()
    start, end = args.start, args.end
    divisors = args.divisors

    print(f"Checking numbers between {start} and {end} for divisors: {divisors}")
    
    results = {}
    for d in divisors:
        results[d] = get_divisible_by(d, start, end)
        print(f"Divisible by {d}: {results[d]}")
    
    if divisors:
        # Find intersection
        common = set(results[divisors[0]])
        for d in divisors[1:]:
            common &= set(results[d])
        
        print(f"\nDivisible by ALL {divisors}: {sorted(list(common))}")
