# Sparse Arrays

- **HackerRank:** [Sparse Arrays](https://www.hackerrank.com/challenges/sparse-arrays/problem)
- **Topic:** Hash Maps / Strings

## Problem description

Given a list of strings and a list of query strings, report how many times
each query occurs in the original list. A query absent from the list has
frequency zero.

## Algorithm and approach

Build a dictionary in one pass over the input strings, incrementing the
frequency of each string. Then look up each query in the dictionary and use
zero as the count when it is absent.

## Python implementation

`matchingStrings(strings, queries)` builds the frequency map and returns
counts in the same order as the queries. The command-line entry point reads
the string count, strings, query count, and queries, then prints each count
on its own line.

## Sample input and output

```text
4
aba
baba
aba
xzxb
3
aba
xzxb
ab
```

```text
2
1
0
```

## Complexity

- **Time:** O(N + Q) expected, where `N` is the number of input strings and
  `Q` is the number of queries. Dictionary insertion and lookup are expected
  O(1) per item.
- **Space:** O(N) for the frequency dictionary, bounded by the number of
  distinct input strings.

## Edge cases

- A query not present in the input has count zero.
- Repeated input strings increase the same frequency.
- Repeated queries each receive the same correct count.
- Strings are compared exactly, including their case.

## What I learned

A hash map avoids rescanning all input strings for every query. Building
frequencies once reduces the expected work from O(N × Q) to O(N + Q).

## Local tests

Run `python3 -m unittest discover -s tests -v` from the repository root. The
suite checks repeated strings and a query that is not present.
