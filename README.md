# aungminkhant-nsc

A collection of professional utility Python scripts with type hints, automated tests, and robust error handling.

## Scripts and Usage

### 1. Factorial Calculator (`factorial.py`)
Calculates the factorial of a given integer.

**Usage:**
```bash
python3 factorial.py <number>
```

### 2. Divisible Numbers Finder (`divisible_numbers.py`)
Finds numbers in a range divisible by multiple divisors.

**Usage:**
```bash
python3 divisible_numbers.py [--start START] [--end END] [divisors ...]
```
Example:
```bash
python3 divisible_numbers.py --start 1 --end 50 5 10
```

### 3. Even or Odd Checker (`even_odd.py`)
Checks if one or more numbers are even or odd.

**Usage:**
```bash
python3 even_odd.py <number1> [number2 ...]
```

### 4. Simple Voting System (`voting_system.py`)
An interactive voting script with age validation and persistent, encoded storage.
- **Persistence:** Votes are saved in `votes.amk`.
- **Security:** Includes a SHA-256 integrity check to detect data tampering.

**Usage:**
```bash
python3 voting_system.py
```

### 5. Square Numbers Printer (`square_numbers.py`)
Outputs square numbers in a specified range.

**Usage:**
```bash
python3 square_numbers.py [--start START] [--end END]
```

## Development

### Type Hints
All scripts are fully type-hinted for better maintainability and IDE support.

### Automated Testing
The project includes a suite of unit tests. To run them:
```bash
python3 -m unittest discover tests
```
