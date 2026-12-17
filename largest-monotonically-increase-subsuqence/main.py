"""Find and display a longest strictly increasing subsequence."""

import argparse
from bisect import bisect_left
import sys
from typing import Sequence


def longest_increasing_subsequence(numbers: Sequence[int]) -> list[int]:
    """Return one longest strictly increasing subsequence of numbers."""
    if not numbers:
        return []

    tail_values: list[int] = []
    tail_indices: list[int] = []
    previous_indices = [-1] * len(numbers)

    for index, value in enumerate(numbers):
        position = bisect_left(tail_values, value)

        if position > 0:
            previous_indices[index] = tail_indices[position - 1]

        if position == len(tail_values):
            tail_values.append(value)
            tail_indices.append(index)
        else:
            tail_values[position] = value
            tail_indices[position] = index

    sequence: list[int] = []
    index = tail_indices[-1]
    while index != -1:
        sequence.append(numbers[index])
        index = previous_indices[index]

    sequence.reverse()
    return sequence


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Cari subsekuens naik terpanjang dari deret bilangan bulat."
    )
    parser.add_argument(
        "numbers",
        nargs="*",
        type=int,
        metavar="ANGKA",
        help="angka-angka deret, misalnya: 10 9 2 5 3 7 101 18",
    )
    args = parser.parse_args()

    if args.numbers:
        numbers = args.numbers
    else:
        if sys.stdin.isatty():
            print("Masukkan deret bilangan bulat yang dipisahkan spasi:")
            raw_input = input().strip()
        else:
            raw_input = sys.stdin.read().strip()
        if not raw_input:
            parser.error("deret angka tidak boleh kosong")
        try:
            numbers = [int(token) for token in raw_input.split()]
        except ValueError:
            parser.error("semua masukan harus berupa bilangan bulat")

    subsequence = longest_increasing_subsequence(numbers)
    print("Panjang subsekuens naik terpanjang:", len(subsequence))
    print("Subsekuens:", " ".join(map(str, subsequence)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
