#!/usr/bin/env python3
"""Compare Alice's and Bob's three ratings."""

import sys


def compareTriplets(a, b):
    """Return [Alice's score, Bob's score] after comparing each rating."""
    alice_score = 0
    bob_score = 0

    for alice_rating, bob_rating in zip(a, b):
        if alice_rating > bob_rating:
            alice_score += 1
        elif alice_rating < bob_rating:
            bob_score += 1

    return [alice_score, bob_score]


def main():
    values = list(map(int, sys.stdin.buffer.read().split()))
    if len(values) < 6:
        return

    alice = values[:3]
    bob = values[3:6]
    print(*compareTriplets(alice, bob))


if __name__ == "__main__":
    main()
