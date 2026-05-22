# aungminkhant-nsc

A collection of utility Python scripts.

## Scripts and Usage

### 1. Factorial Calculator (`factorial.py`)
Calculates the factorial of a given integer.

**Usage:**
```bash
python3 factorial.py <number>
```
Example:
```bash
python3 factorial.py 5
# Output: The factorial of 5 is 120
```

### 2. Divisible Numbers Finder (`divisible_numbers.py`)
Lists numbers between 1 and 100 that are divisible by 3, 6, and 7 individually, as well as those divisible by all three.

**Usage:**
```bash
python3 divisible_numbers.py
```

### 3. Even or Odd Checker (`even_odd.py`)
Checks if one or more numbers are even or odd.

**Usage:**
```bash
python3 even_odd.py <number1> [number2 ...]
```
Example:
```bash
python3 even_odd.py 1 2 10 15
# Output:
# 1 is odd.
# 2 is even.
# 10 is even.
# 15 is odd.
```

### 4. Simple Voting System (`voting_system.py`)
An interactive script that allows users to vote for candidates if they are 18 years or older. Votes are persisted in a base64-encoded file named `votes.amk`.

**Usage:**
```bash
python3 voting_system.py
```
Follow the interactive prompts to enter your name, age, and choice of candidate. Type `exit` to finish and see the results.
