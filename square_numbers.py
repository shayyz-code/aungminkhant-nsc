def print_squares(start, end):
    print(f"Square numbers from {start} to {end}:")
    for num in range(start, end + 1):
        print(f"{num}^2 = {num**2}")

if __name__ == "__main__":
    print_squares(2, 100)
