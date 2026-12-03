# Dynamic Array

- **HackerRank:** [Dynamic Array](https://www.hackerrank.com/challenges/dynamic-array/problem)
- **Topic:** Data Structures / Dynamic Sequences

## Problem description

Create `N` empty sequences and process two query types. For each query, choose
the sequence with index `(x XOR lastAnswer) % N`. Type 1 appends `y` to that
sequence. Type 2 uses `y % sequenceLength` to select an element, updates
`lastAnswer`, and outputs it.

## Algorithm and approach

Store the sequences as a list of lists. For every query, calculate its
sequence index with XOR and modulo. Append for type 1; for type 2, read the
indexed value, update `lastAnswer`, and save it for output.

## Python implementation

`dynamicArray(n, queries)` processes the supplied queries in order and returns
all type-2 answers. The entry point reads `N`, the number of queries, and each
query from standard input, then prints answers one per line.

## Sample input and output

```text
2 5
1 0 5
1 1 7
1 0 3
2 1 0
2 1 1
```

```text
7
3
```

The first type-2 query reads `7` and sets `lastAnswer` to `7`; the next
sequence index changes because it uses the updated answer.

## Complexity

- **Time:** O(N + Q), where `N` empty lists are initialized and `Q` queries
  are processed. List append is amortized O(1).
- **Space:** O(N + Q) in the worst case: `N` sequence containers plus at most
  one appended value per type-1 query and the collected outputs.

## Edge cases

- `lastAnswer` starts at zero and is updated only by type-2 queries.
- The element index is reduced modulo the selected sequence's length.
- Valid HackerRank input guarantees that a type-2 query selects a non-empty
  sequence.

## What I learned

The query state affects future indexing, so it must be updated after each
type-2 operation. XOR and modulo determine the sequence while nested lists
support dynamic appends.

## Local tests

Run `python3 -m unittest discover -s tests -v` from the repository root. The
suite tests the sample query flow and a one-sequence case.
