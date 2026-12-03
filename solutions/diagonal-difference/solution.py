#!/usr/bin/env python3
"""Compute the absolute difference between a square matrix's diagonals."""

import sys


def diagonalDifference(arr):
    """Return the absolute difference between the two diagonal sums."""
    primary_sum = 0
    secondary_sum = 0
    size = len(arr)

    for row in range(size):
        primary_sum += arr[row][row]
        secondary_sum += arr[row][size - 1 - row]

    return abs(primary_sum - secondary_sum)


def main():
    values = list(map(int, sys.stdin.buffer.read().split()))
    if not values:
        return

    size = values[0]
    matrix_values = values[1:]
    matrix = [
        matrix_values[row * size : (row + 1) * size]
        for row in range(size)
    ]
    print(diagonalDifference(matrix))


if __name__ == "__main__":
    main()
