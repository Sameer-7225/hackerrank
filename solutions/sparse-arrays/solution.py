#!/usr/bin/env python3
"""Count query-string occurrences using a frequency dictionary."""

import sys


def matchingStrings(strings, queries):
    """Return the occurrence count for each query in its input order."""
    frequencies = {}
    for value in strings:
        frequencies[value] = frequencies.get(value, 0) + 1

    return [frequencies.get(query, 0) for query in queries]


def main():
    input_stream = sys.stdin
    first_line = input_stream.readline()
    if not first_line:
        return

    string_count = int(first_line)
    strings = [input_stream.readline().rstrip("\n") for _ in range(string_count)]

    query_count_line = input_stream.readline()
    if not query_count_line:
        return
    query_count = int(query_count_line)
    queries = [input_stream.readline().rstrip("\n") for _ in range(query_count)]

    for count in matchingStrings(strings, queries):
        print(count)


if __name__ == "__main__":
    main()
