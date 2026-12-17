import unittest
from unittest.mock import patch

from main import main, longest_increasing_subsequence


class LongestIncreasingSubsequenceTests(unittest.TestCase):
    @patch(
        "sys.argv",
        ["main.py", "10", "9", "2", "5", "3", "7", "101", "18"],
    )
    def test_command_line_prints_result(self) -> None:
        print("\nContoh output program saat tes:")
        self.assertEqual(main(), 0)

    def test_returns_a_longest_subsequence(self) -> None:
        result = longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18])
        self.assertEqual(len(result), 4)
        self.assertTrue(all(left < right for left, right in zip(result, result[1:])))
        self.assertTrue(_is_subsequence(result, [10, 9, 2, 5, 3, 7, 101, 18]))

    def test_duplicate_values_do_not_extend_strict_subsequence(self) -> None:
        self.assertEqual(longest_increasing_subsequence([2, 2, 2]), [2])

    def test_decreasing_and_negative_values(self) -> None:
        self.assertEqual(longest_increasing_subsequence([3, 2, 1]), [1])
        numbers = [-4, -2, -3, 0]
        result = longest_increasing_subsequence(numbers)
        self.assertEqual(len(result), 3)
        self.assertTrue(all(left < right for left, right in zip(result, result[1:])))
        self.assertTrue(_is_subsequence(result, numbers))

    def test_empty_input(self) -> None:
        self.assertEqual(longest_increasing_subsequence([]), [])


def _is_subsequence(candidate: list[int], numbers: list[int]) -> bool:
    candidate_index = 0
    for number in numbers:
        if candidate_index < len(candidate) and candidate[candidate_index] == number:
            candidate_index += 1
    return candidate_index == len(candidate)


if __name__ == "__main__":
    unittest.main()
