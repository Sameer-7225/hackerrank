# Time Conversion

- **HackerRank:** [Time Conversion](https://www.hackerrank.com/challenges/time-conversion/problem)
- **Topic:** Strings and Logic

## Problem description

Convert a time from 12-hour format with an `AM` or `PM` suffix to 24-hour
format. The suffix is removed from the result.

## Algorithm and approach

Read the hour and suffix. For `12AM`, change the hour to `00`; for other AM
hours, keep the hour. For `12PM`, keep `12`; for other PM hours, add 12.
Preserve the minutes and seconds and format the hour with two digits.

## Python implementation

`timeConversion(s)` performs a fixed number of string operations and returns
the converted time. The command-line entry point reads one line and prints
the converted value.

## Sample input and output

```text
07:05:45PM
```

```text
19:05:45
```

## Complexity

- **Time:** O(1), since the input has a fixed time-string format.
- **Space:** O(1), excluding the returned output string.

## Edge cases

- `12:00:00AM` becomes `00:00:00`.
- `12:00:00PM` stays `12:00:00`.
- `01:00:00PM` becomes `13:00:00`.

## What I learned

Explicitly separating the two special noon and midnight cases prevents common
off-by-12 errors when converting between clock formats.

## Local tests

Run `python3 -m unittest discover -s tests -v` from the repository root. The
suite covers a regular PM time, midnight, and noon.
