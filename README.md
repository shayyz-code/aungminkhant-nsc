# aungminkhant-nsc

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![NCC Level](https://img.shields.io/badge/NCC-Level%205%20Computing-orange)
![Subject](https://img.shields.io/badge/Subject-NSC-green)
![License](https://img.shields.io/badge/license-MIT-blue)
![Tests](https://github.com/shayyz-code/aungminkhant-nsc/actions/workflows/python-tests.yml/badge.svg)

**Project Context:** This repository contains classwork for the **NCC Level 5 Computing** class, specifically for the **NSC (Network Security and Cryptography)** subject.

A collection of professional utility Python scripts with type hints, automated tests, and robust error handling.

## Scripts and Detailed Explanations

### 1. Factorial Calculator (`factorial.py`)
Calculates the factorial of a given integer using an iterative approach.

*   **Logic:** The script takes an integer $n$. If $n < 0$, it returns `None` as factorials are undefined for negative numbers. For $n=0$ or $n=1$, it returns 1. Otherwise, it iteratively multiplies a result variable from 1 up to $n$.
*   **Implementation:** Uses `argparse` for CLI input and includes Python type hints (`Optional[int]`).

**Usage:**
```bash
python3 factorial.py <number>
```

### 2. Divisible Numbers Finder (`divisible_numbers.py`)
A generalized tool to find numbers within a range that are divisible by a set of divisors.

*   **Logic:** It generates lists of multiples for each divisor within the specified range. To find numbers divisible by *all* provided divisors, it uses Python `set` intersections, ensuring high performance even for larger ranges.
*   **Implementation:** Supports optional `--start` and `--end` flags (defaulting to 1-100) and accepts any number of positional integer divisors.

**Usage:**
```bash
python3 divisible_numbers.py [--start START] [--end END] [divisors ...]
```

### 3. Even or Odd Checker (`even_odd.py`)
Determines the parity of one or more integers.

*   **Logic:** Uses the modulo operator (`% 2`). If the remainder is 0, the number is even; otherwise, it is odd.
*   **Implementation:** Designed to process multiple inputs in a single command execution using `nargs="+"` in the argument parser.

**Usage:**
```bash
python3 even_odd.py <number1> [number2 ...]
```

### 4. Simple Voting System (`voting_system.py`)
An interactive voting application with strict age validation and secure persistence.

*   **Logic:** 
    *   **Age Check:** Validates that the user is $\ge 18$ before permitting a vote.
    *   **Persistence:** Saves and loads data from `votes.amk`.
    *   **Security:** To meet NSC project requirements, the data is JSON-serialized, Base64-encoded, and protected by a **SHA-256 HMAC-style integrity check**. Every time the file is loaded, the script re-calculates the hash of the vote counts and compares it to the stored checksum to detect manual tampering.
*   **Implementation:** Uses an interactive `while` loop with robust error handling for user input.

**Usage:**
```bash
python3 voting_system.py
```

### 5. Square Numbers Printer (`square_numbers.py`)
Prints the squares of all integers within a defined range.

*   **Logic:** Uses a simple `for` loop to iterate through the range and calculates the square using the exponentiation operator (`**2`).
*   **Implementation:** Generalized to allow custom start and end points via CLI arguments.

**Usage:**
```bash
python3 square_numbers.py [--start START] [--end END]
```

## Development and Standards

### Type Hints
All scripts are fully type-hinted to improve code clarity and enable static analysis.

### Automated Testing
Reliability is ensured through unit tests located in the `tests/` directory. These tests cover edge cases such as zero values, negative inputs, and empty ranges.

To run the full test suite:
```bash
python3 -m unittest discover tests
```
