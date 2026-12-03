# Diagonal Difference

- **HackerRank:** [Diagonal Difference](https://www.hackerrank.com/challenges/diagonal-difference/problem)
- **Topic:** 2D Arrays / Matrices

## Problem description

Given a square matrix, find the absolute difference between the sum of its
primary diagonal (top-left to bottom-right) and its secondary diagonal
(top-right to bottom-left).

## Algorithm and approach

Visit each row once. For row index `i` in a matrix of size `N`, the primary
diagonal element is `arr[i][i]` and the secondary diagonal element is
`arr[i][N - 1 - i]`. Add the two values to separate running sums and return
their absolute difference. In an odd-sized matrix, the center belongs to both
diagonals, as required.

## Python implementation

`diagonalDifference(arr)` maintains only two running totals, so the calculation
uses constant extra space. The command-line entry point reads the matrix in
HackerRank format and prints one integer.

## Sample input and output

```text
3
11 2 4
4 5 6
10 8 -12
```

```text
15
```

The diagonal sums are `11 + 5 + (-12) = 4` and `4 + 5 + 10 = 19`; their
absolute difference is `15`.

## Complexity

- **Time:** O(N), visiting one element on each diagonal per row.
- **Space:** O(1) auxiliary space for the sums. The command-line parser stores
  the input matrix, which is not counted as algorithmic auxiliary space.

## Edge cases

- A 1 × 1 matrix returns zero because both diagonals contain the same value.
- Negative values are handled normally.
- Equal diagonal sums return zero.

## What I learned

Using row and column indices directly avoids extra traversals and allows the
diagonal sums to be computed in one pass with only two accumulators.

## Local tests

Run `python3 -m unittest discover -s tests -v` from the repository root. The
suite includes the sample and a 1 × 1 matrix case.
