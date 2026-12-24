# 1
# # def average(nums):
# #     if len(nums) == 0:
# #         return 0
# #     return sum(nums) / len(nums)

# # def biggest(nums):
# #     if len(nums) == 0:
# #         return None
# #     return max(nums)

# # def is_prime(n):
# #     if n <= 1:
# #         return False
# #     for i in range(2, int(n ** 0.5) + 1):
# #         if n % i == 0:
# #             return False
# #     return True

# 2
# """
# This module provides basic mathematical utility functions.
# """
# def average(nums: list[float]) -> float:
#     """Return the average of a list of numbers.

#     Args:
#         nums: A list of numbers. May be empty.

#     Returns:
#         The average as a float, or 0.0 if the list is empty.
#     """
#     if len(nums) == 0:
#         return 0.0
#     return sum(nums) / len(nums)


# def biggest(nums: list[float]) -> float | None:
#     """Return the biggest number from a list.
#     Args:
#         nums: A list of numbers. May be empty.
#     Returns:
#         The biggest number, or None if the list is empty.
#     """
#     if len(nums) == 0:
#         return None
#     return max(nums)

# def is_prime(n: int) -> bool:
#     """Return whether a number is prime.
#     Args:
#         n: An integer to check.
#     Returns:
#         True if the number is prime, otherwise False.
#         Numbers less than or equal to 1 are not prime.
#     """
#     if n <= 1:
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#     return True

# 3
# """
# This module provides basic mathematical utility functions.
# """
# from typing import Optional

# def average(nums: list[int]) -> float:
#     """Return the average of a list of numbers.
#     Args:
#         nums: A list of integers. May be empty.
#     Returns:
#         The average as a float, or 0.0 if the list is empty.
#     """
#     if not nums:
#         return 0.0
#     return sum(nums) / len(nums)
#     # return "Hello, World!"

# def biggest(nums: list[int]) -> Optional[int]:
#     """Return the biggest number from a list.
#     Args:
#         nums: A list of integers. May be empty.
#     Returns:
#         The biggest integer, or None if the list is empty.
#     """
#     if not nums:
#         return None
#     return max(nums)

# def is_prime(n: int) -> bool:
#     """Return whether a number is prime.
#     Args:
#         n: An integer to check.
#     Returns:
#         True if prime, otherwise False.
#     """
#     if n <= 1:
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#     return True

# 4
# """
# This module provides basic mathematical utility functions.
# """
# def average(nums: list[int]) -> float:
#     """Return the average of a list of numbers."""
#     if not nums:
#         return 0.0
#     return sum(nums) / len(nums)


# def biggest(nums: list[int]) -> int | None:
#     """Return the biggest number from a list."""
#     if not nums:
#         return None
#     return max(nums)


# def is_prime(n: int) -> bool:
#     """Return whether a number is prime."""
#     if n <= 1:
#         return False

#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False

#     return True


# 5
def average(nums: list[int]) -> float:
    if not nums:
        return 0.0
    return sum(nums) / len(nums)


def biggest(nums: list[int]) -> int | None:
    if not nums:
        return None
    return max(nums)


def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
