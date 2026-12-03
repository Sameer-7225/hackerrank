# Studio Report: HackerRank Algorithmic Problem-Solving & Portfolio Integration

**Student:** Sameer Ali  
**Roll number:** [ENTER YOUR ROLL NUMBER]  
**Course:** Portfolio Building (B25CS0311)  
**Semester:** 3rd Semester B.Tech CSE  
**Repository:** [ADD YOUR GITHUB REPOSITORY URL]  
**HackerRank profile:** [ADD YOUR PUBLIC HACKERRANK PROFILE URL]

---

## Introduction

This project presents five foundational algorithmic solutions implemented in
Python 3 for HackerRank. The selected problems exercise matrix traversal,
dynamic sequences, string conversion, array comparison, and frequency
counting. Each solution is organized as a standalone online-judge program and
is supported by problem-specific documentation, sample cases, complexity
analysis, and local command-line tests. The repository is intended to
demonstrate both working code and an understanding of the decisions behind
that code. HackerRank submission and badge evidence will be added only after
the activities have been genuinely completed.

## Objectives

- Implement all five required HackerRank problems using readable Python 3.
- Apply suitable algorithms and data structures to meet the expected
  constraints.
- Describe time complexity, space complexity, and relevant edge cases.
- Verify program input and output behavior with repeatable local tests.
- Maintain a professional repository suitable for evaluation and portfolio
  use.

## Problems completed in this project

1. **Diagonal Difference** — sums the primary and secondary diagonals of a
   square matrix and returns their absolute difference.
2. **Dynamic Array** — processes sequence append and retrieval queries using
   XOR-based sequence selection and the changing `lastAnswer`.
3. **Time Conversion** — converts 12-hour AM/PM notation to 24-hour time,
   including the special midnight and noon cases.
4. **Compare the Triplets** — awards points by comparing Alice's and Bob's
   three ratings.
5. **Sparse Arrays** — counts query-string occurrences with a frequency
   dictionary.

## Technologies used

- Python 3 for solution implementation and tests.
- HackerRank for algorithm exercises and, after completion, submission
  verification.
- Git for source history and version control.
- GitHub for repository hosting and portfolio presentation.

## Algorithmic optimization reflection

Working through these problems reinforced that optimization starts with
understanding the work repeated by a straightforward solution. For the
diagonal problem, direct index calculations visit both diagonals in one pass
instead of traversing unrelated matrix cells. The triplet comparison also
needs only one pass because its input has a fixed size. Time conversion
requires explicit handling of midnight and noon, but its fixed-format input
makes the conversion constant time.

The most useful data-structure lesson came from Sparse Arrays. Searching the
entire input list separately for every query can take O(N × Q) time. Building
a hash map of string frequencies once reduces the expected work to O(N + Q),
at the cost of O(N) additional storage. Dynamic Array showed a different use
of arrays: a list of lists supports appending values while XOR and modulo
select the active sequence. Its storage grows with both the initial number of
sequences and the values appended by queries, so complexity claims should
state their assumptions.

Finally, testing matters as much as choosing an efficient algorithm. Sample
inputs check the normal path, while boundary cases such as a one-element
matrix, tied scores, absent strings, midnight, and noon catch common mistakes.
Clear complexity analysis, careful input/output handling, and repeatable
tests make solutions more reliable and easier to explain.

## Evidence to add after completing HackerRank activities

- **Accepted submissions:** place genuine screenshots in
  `screenshots/accepted-submissions/`.
- **Required 3-Star badge:** place a genuine HackerRank badge screenshot in
  `screenshots/hackerrank-badges/`.
- **Public profile:** replace the profile placeholder above and in the main
  README with the actual public profile URL.

No acceptance result, badge, or account achievement is represented as already
earned by this report.

---

*This Markdown report can be exported to PDF using a Markdown editor or a
document converter that supports page layout.*
