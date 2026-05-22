def get_divisible_by(n, start, end):
    return [num for num in range(start, end + 1) if num % n == 0]

if __name__ == "__main__":
    start, end = 1, 100
    
    div_by_3 = get_divisible_by(3, start, end)
    div_by_6 = get_divisible_by(6, start, end)
    div_by_7 = get_divisible_by(7, start, end)
    
    div_by_all = [num for num in div_by_3 if num in div_by_6 and num in div_by_7]

    print(f"Numbers between {start} and {end}:")
    print(f"Divisible by 3: {div_by_3}")
    print(f"\nDivisible by 6: {div_by_6}")
    print(f"\nDivisible by 7: {div_by_7}")
    print(f"\nDivisible by 3, 6, AND 7: {div_by_all}")
