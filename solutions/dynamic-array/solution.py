#!/usr/bin/env python3
"""Process Dynamic Array queries using XOR-based sequence selection."""

import sys


def dynamicArray(n, queries):
    """Return the answers produced by the type-2 queries."""
    sequences = [[] for _ in range(n)]
    last_answer = 0
    answers = []

    for query_type, x, y in queries:
        sequence_index = (x ^ last_answer) % n

        if query_type == 1:
            sequences[sequence_index].append(y)
        else:
            last_answer = sequences[sequence_index][y % len(sequences[sequence_index])]
            answers.append(last_answer)

    return answers


def main():
    values = list(map(int, sys.stdin.buffer.read().split()))
    if not values:
        return

    n, query_count = values[0], values[1]
    queries = [
        tuple(values[index : index + 3])
        for index in range(2, 2 + query_count * 3, 3)
    ]

    for answer in dynamicArray(n, queries):
        print(answer)


if __name__ == "__main__":
    main()
