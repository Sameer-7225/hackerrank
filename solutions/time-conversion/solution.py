#!/usr/bin/env python3
"""Convert a 12-hour time string to 24-hour time."""

import sys


def timeConversion(s):
    """Return a 12-hour time string in 24-hour format."""
    suffix = s[-2:]
    hour = int(s[:2])

    if suffix == "AM":
        hour = 0 if hour == 12 else hour
    else:
        hour = 12 if hour == 12 else hour + 12

    return f"{hour:02d}{s[2:-2]}"


def main():
    time_string = sys.stdin.readline().strip()
    if time_string:
        print(timeConversion(time_string))


if __name__ == "__main__":
    main()
