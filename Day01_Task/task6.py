def calculate_stats(numbers: list[float]) -> dict:
  # Calculate minimum, maximum, mean, and count of numbers.
    if not numbers:
        return {"error": "Empty list"}

    return {
        "min": min(numbers),
        "max": max(numbers),
        "mean": sum(numbers) / len(numbers),
        "count": len(numbers)
    }


def safe_divide(a: float, b: float) -> float | str:
    # Divide two numbers safely and handle division by zero.
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"


# Testing calculate_stats
numbers = [10, 20, 30, 40, 50]

print("Statistics:", calculate_stats(numbers))

# Testing empty list
print("Empty List:", calculate_stats([]))

# Testing safe_divide
print("Division:", safe_divide(10, 2))
print("Division by zero:", safe_divide(10, 0))