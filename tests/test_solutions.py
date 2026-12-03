"""Command-line regression tests for the five HackerRank solutions."""

import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run_solution(relative_path, input_text):
    result = subprocess.run(
        [sys.executable, str(ROOT / relative_path)],
        input=input_text,
        text=True,
        capture_output=True,
        check=True,
    )
    return result.stdout.strip()


class SolutionCommandLineTests(unittest.TestCase):
    def test_diagonal_difference_sample(self):
        self.assertEqual(
            run_solution(
                "solutions/diagonal-difference/solution.py",
                "3\n11 2 4\n4 5 6\n10 8 -12\n",
            ),
            "15",
        )

    def test_diagonal_difference_single_cell(self):
        self.assertEqual(
            run_solution("solutions/diagonal-difference/solution.py", "1\n9\n"),
            "0",
        )

    def test_dynamic_array_sample(self):
        self.assertEqual(
            run_solution(
                "solutions/dynamic-array/solution.py",
                "2 5\n1 0 5\n1 1 7\n1 0 3\n2 1 0\n2 1 1\n",
            ),
            "7\n3",
        )

    def test_dynamic_array_single_sequence(self):
        self.assertEqual(
            run_solution(
                "solutions/dynamic-array/solution.py",
                "1 3\n1 0 42\n2 0 0\n2 0 1\n",
            ),
            "42\n42",
        )

    def test_time_conversion_regular_pm(self):
        self.assertEqual(
            run_solution(
                "solutions/time-conversion/solution.py", "07:05:45PM\n"
            ),
            "19:05:45",
        )

    def test_time_conversion_midnight(self):
        self.assertEqual(
            run_solution(
                "solutions/time-conversion/solution.py", "12:00:00AM\n"
            ),
            "00:00:00",
        )

    def test_time_conversion_noon(self):
        self.assertEqual(
            run_solution(
                "solutions/time-conversion/solution.py", "12:00:00PM\n"
            ),
            "12:00:00",
        )

    def test_compare_triplets_sample(self):
        self.assertEqual(
            run_solution(
                "solutions/compare-the-triplets/solution.py",
                "5 6 7\n3 6 10\n",
            ),
            "1 1",
        )

    def test_compare_triplets_all_ties(self):
        self.assertEqual(
            run_solution(
                "solutions/compare-the-triplets/solution.py",
                "1 2 3\n1 2 3\n",
            ),
            "0 0",
        )

    def test_sparse_arrays_repeated_and_missing(self):
        self.assertEqual(
            run_solution(
                "solutions/sparse-arrays/solution.py",
                "4\naba\nbaba\naba\nxzxb\n3\naba\nxzxb\nab\n",
            ),
            "2\n1\n0",
        )

    def test_sparse_arrays_repeated_queries(self):
        self.assertEqual(
            run_solution(
                "solutions/sparse-arrays/solution.py",
                "3\nred\nblue\nred\n2\nred\nred\n",
            ),
            "2\n2",
        )


if __name__ == "__main__":
    unittest.main()
