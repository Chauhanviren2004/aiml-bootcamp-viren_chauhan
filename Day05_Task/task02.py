"""
This module provides basic mathematical utility functions.
"""


def average(nums: list[float]) -> float:
    """Return the average of a list of numbers.

    Args:
        nums: A list of numbers. May be empty.

    Returns:
        The average as a float, or 0.0 if the list is empty.
    """
    if len(nums) == 0:
        return 0.0
    return sum(nums) / len(nums)


def biggest(nums: list[float]) -> float | None:
    """Return the biggest number from a list.
    Args:
        nums: A list of numbers. May be empty.
    Returns:
        The biggest number, or None if the list is empty.
    """
    if len(nums) == 0:
        return None
    return max(nums)


def is_prime(n: int) -> bool:
    """Return whether a number is prime.
    Args:
        n: An integer to check.
    Returns:
        True if the number is prime, otherwise False.
        Numbers less than or equal to 1 are not prime.
    """
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
