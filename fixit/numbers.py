"""Greatest common divisor and least common multiple helpers."""

import math
from typing import List, Tuple


def _check_positive(*values: int) -> None:
    """Raise ValueError unless every value is a positive integer."""
    for value in values:
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            raise ValueError(
                f"Error: both numbers must be positive integers, got {value!r}"
            )


def gcd_lcm(a: int, b: int) -> Tuple[int, int]:
    """Return the greatest common divisor and least common multiple of two numbers.

    Args:
        a: First positive integer.
        b: Second positive integer.

    Returns:
        A tuple ``(gcd, lcm)``.

    Raises:
        ValueError: If either number is not a positive integer.
    """
    _check_positive(a, b)
    divisor = math.gcd(a, b)
    return divisor, a // divisor * b


def collatz_sequence(n: int) -> List[int]:
    """Return the Collatz sequence starting at ``n`` and ending at 1.

    Even numbers are divided by 2 and odd numbers are multiplied by 3 and
    increased by 1, until the value reaches 1.

    Args:
        n: Starting positive integer.

    Returns:
        A list of integers beginning with ``n`` and ending with ``1``.

    Raises:
        ValueError: If ``n`` is not a positive integer.
    """
    _check_positive(n)
    sequence = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        sequence.append(n)
    return sequence


def is_armstrong(n: int) -> bool:
    """Return True if ``n`` is an Armstrong number.

    An Armstrong number equals the sum of its digits, each raised to the
    power of the number of digits (for example 153 = 1**3 + 5**3 + 3**3).

    Args:
        n: A non-negative integer.

    Returns:
        ``True`` if ``n`` is an Armstrong number, otherwise ``False``.

    Raises:
        ValueError: If ``n`` is not a non-negative integer.
    """
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError(
            f"Error: number must be a non-negative integer, got {n!r}"
        )
    digits = str(n)
    power = len(digits)
    return sum(int(digit) ** power for digit in digits) == n


def fibonacci_sequence(n: int) -> list[int]:
    """Return the first ``n`` Fibonacci numbers, starting with zero.

    Args:
        n: Number of values to generate, from 1 through 1000.

    Returns:
        A list beginning ``0, 1, 1, 2, 3, 5`` and containing ``n`` values.

    Raises:
        ValueError: If ``n`` is not an integer between 1 and 1000.
    """
    if (
        not isinstance(n, int)
        or isinstance(n, bool)
        or n < 1
        or n > 1000
    ):
        raise ValueError(
            f"Error: n must be an integer between 1 and 1000, got {n!r}"
        )

    sequence = []
    current, following = 0, 1
    for _ in range(n):
        sequence.append(current)
        current, following = following, current + following
    return sequence
