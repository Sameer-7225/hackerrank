# HackerRank Algorithmic Problem-Solving & Portfolio Integration

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)
![Status](https://img.shields.io/badge/Project-Assignment%20Portfolio-2ea44f)
![License](https://img.shields.io/badge/Use-Educational-lightgrey)

A beginner-friendly portfolio of five Python 3 solutions to core HackerRank
algorithmic problems. Each solution follows the online judge's standard input
and output format and is accompanied by an explanation, complexity analysis,
and edge cases. Authentic HackerRank evidence can be added after completing the
submissions.

## Student and course details

| Field | Details |
|---|---|
| Student | Sameer Ali |
| Roll number | **[R26EF832]** |
| Course | Portfolio Building (B25CS0311) |
| Semester | 3rd Semester B.Tech CSE |

## Project objectives

- Implement five required problems using clear, efficient Python 3.
- Practice arrays, matrices, strings, and hash maps.
- Explain each algorithm and its time and space costs.
- Test each command-line solution with normal and edge-case inputs.
- Prepare an honest, publishable portfolio with space for genuine activity evidence.

## Technologies

Python 3 · HackerRank · Git · GitHub

## Repository structure

```text
HackerRank-3rdSem-Portfolio/
├── README.md
├── solutions/
│   ├── diagonal-difference/
│   │   ├── solution.py
│   │   └── README.md
│   ├── dynamic-array/
│   │   ├── solution.py
│   │   └── README.md
│   ├── time-conversion/
│   │   ├── solution.py
│   │   └── README.md
│   ├── compare-the-triplets/
│   │   ├── solution.py
│   │   └── README.md
│   └── sparse-arrays/
│       ├── solution.py
│       └── README.md
├── tests/
│   └── test_solutions.py
├── screenshots/
│   ├── accepted-submissions/
│   └── hackerrank-badges/
├── docs/
│   └── complexity-analysis.md
└── report/
    └── studio-report.md
```

## Problem portfolio

| Problem | HackerRank difficulty | Topic | Time | Auxiliary space |
|---|---:|---|---:|---:|
| [Diagonal Difference](solutions/diagonal-difference/README.md) | Easy | 2D Arrays | O(N) | O(1) |
| [Dynamic Array](solutions/dynamic-array/README.md) | Easy | Data Structures | O(N + Q) | O(N + Q)* |
| [Time Conversion](solutions/time-conversion/README.md) | Easy | Strings and Logic | O(1) | O(1) |
| [Compare the Triplets](solutions/compare-the-triplets/README.md) | Easy | Implementation | O(1) | O(1) |
| [Sparse Arrays](solutions/sparse-arrays/README.md) | Medium | Hash Maps / Strings | O(N + Q) | O(N) |

`N` is the input size and `Q` is the number of queries. The Dynamic Array
implementation creates `N` sequences and can append at most `Q` values; its
worst-case stored data is therefore O(N + Q). Some assignment descriptions
write O(N) when `N` means the total number of stored elements.

## HackerRank profile and evidence

- Public HackerRank profile: **[ADD YOUR PUBLIC PROFILE URL]**
- GitHub repository: **[https://github.com/Sameer-7225/hackerrank.git]**
- Accepted submissions: add genuine screenshots under
  [`screenshots/accepted-submissions/`](screenshots/accepted-submissions/).
- 3-Star badge: add a genuine screenshot under
  [`screenshots/hackerrank-badges/`](screenshots/hackerrank-badges/).

No submission, profile, or badge is claimed by this repository. Replace the
placeholders only after completing the corresponding HackerRank activities.

## Local verification

Run all command-line test cases from the repository root:

```bash
python3 -m unittest discover -s tests -v
```

Each `solution.py` can also be run directly with HackerRank-formatted input,
for example:

```bash
python3 solutions/time-conversion/solution.py
```

## Learning outcomes

- Selecting a data structure that matches the operation pattern.
- Using diagonal indexing and constant-space iteration for matrices.
- Applying XOR to select dynamic sequences and track query state.
- Handling string boundary cases explicitly, including midnight and noon.
- Replacing repeated string scans with one hash-map frequency pass.
- Checking complexity claims and validating behavior with edge-case tests.

## Git and GitHub publishing commands

Run these commands from the project directory. Replace the name/email if
needed, and ensure the repository is not already initialized.

```bash
git init
git branch -M main
git config user.name "Sameer Ali"
git config user.email "YOUR_EMAIL@example.com"
git add .
git commit -m "Add HackerRank algorithm portfolio solutions"
```

Create the GitHub repository and push the current branch using GitHub CLI:

```bash
gh auth login
gh repo create HackerRank-3rdSem-Portfolio --public --source=. --remote=origin
git push -u origin main
```

If you created the GitHub repository on the website instead, connect it with:

```bash
git remote add origin https://github.com/YOUR_USERNAME/HackerRank-3rdSem-Portfolio.git
git push -u origin main
```
