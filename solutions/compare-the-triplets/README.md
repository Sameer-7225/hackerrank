# Compare the Triplets

- **HackerRank:** [Compare the Triplets](https://www.hackerrank.com/challenges/compare-the-triplets/problem)
- **Topic:** Basic Implementation

## Problem description

Compare Alice's and Bob's ratings in three categories. A participant receives
one point for each category in which their rating is higher. Equal ratings
give neither participant a point.

## Algorithm and approach

Visit the corresponding values in both arrays. Increment Alice's score when
her value is greater, increment Bob's score when his value is greater, and do
nothing for a tie.

## Python implementation

`compareTriplets(a, b)` returns the two scores in Alice-then-Bob order.
The entry point reads the two rows of three integers and prints the scores
space-separated as required by HackerRank.

## Sample input and output

```text
5 6 7
3 6 10
```

```text
1 1
```

Alice wins the first category, the second is a tie, and Bob wins the third.

## Complexity

- **Time:** O(1), because exactly three ratings are compared.
- **Space:** O(1), because only two score counters are needed (excluding
  input and the returned two-item result).

## Edge cases

- All tied ratings produce `0 0`.
- One participant can win all three categories.
- The rating values may be equal or different; each category is handled
  independently.

## What I learned

Small fixed-size problems can be solved clearly with a single pass and
conditional comparisons, while preserving the exact output order expected by
the judge.

## Local tests

Run `python3 -m unittest discover -s tests -v` from the repository root. The
suite includes the sample and an all-tie case.
