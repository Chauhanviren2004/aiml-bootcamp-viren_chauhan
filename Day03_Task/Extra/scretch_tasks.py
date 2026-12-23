
import re
import time
from functools import lru_cache, partial
from itertools import groupby

# Create app.log if it does not exist
import os

if not os.path.exists("app.log"):
    with open("app.log", "w") as file:
        for i in range(250):
            file.write(
                f"2026-12-23 10:{i % 60:02d}:00 ERROR Database connection failed\n"
            )
# TASK 1: Chain Generators

print("\nTASK 1: Chain Generators")

def read_logs():
    with open("app.log", "r") as file:
        for line in file:
            print("Reading line...")
            yield line.strip()

errors = (line for line in read_logs() if "ERROR" in line)

messages = (
    line.split("ERROR", 1)[1].strip()
    for line in errors
)

for msg in messages:
    print("Error message:", msg)


# TASK 2: lru_cache Fibonacci

print("\nTASK 2: lru_cache")

def fib_slow(n):
    if n <= 1:
        return n
    return fib_slow(n - 1) + fib_slow(n - 2)


@lru_cache(maxsize=None)
def fib_fast(n):
    if n <= 1:
        return n
    return fib_fast(n - 1) + fib_fast(n - 2)


start = time.time()
print("Without cache:", fib_slow(35))
print("Time:", time.time() - start)

start = time.time()
print("With cache:", fib_fast(35))
print("Time:", time.time() - start)


# TASK 3: Indian Phone Number Validation

print("\nTASK 3: Phone Number Validation")

pattern = r"^[6-9]\d{9}$"

numbers = [
    "9876543210",
    "8765432109",
    "7654321098",
    "+919876543210",
    "09876543210",
    "98765-43210"
]

for number in numbers:
    if re.fullmatch(pattern, number):
        print("Valid:", number)
    else:
        print("Rejected:", number)


# TASK 4: itertools.groupby

print("\nTASK 4: Group Logs By Date")

with open("app.log", "r") as file:
    lines = [line.strip() for line in file if line.strip()]

lines.sort(key=lambda x: x[:10])

for date, entries in groupby(lines, key=lambda x: x[:10]):
    print("\nDate:", date)

    for entry in entries:
        print(entry)


# TASK 5: functools.partial

print("\nTASK 5: functools.partial")

def multiply(a, b):
    return a * b


double = partial(multiply, 2)

print("Double of 5:", double(5))
print("Double of 10:", double(10))
