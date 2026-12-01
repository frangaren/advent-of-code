from collections import Counter
from collections.abc import Generator
from math import prod
from typing import TextIO

from solutions.shared.solution import Solution

type Input = Generator[int]
type Output = int


class Day02aSolution(Solution[Input, Output]):
    day = "day01b"

    def read_input(self, file: TextIO) -> Input:
        for line in file:
            yield int(line)

    def write_output(self, output: Output, file: TextIO) -> None:
        file.write(f"{output}\n")

    def solve(self, input: Input) -> Output:
        # Build a reverse counter by using an empty one and substracting the
        # input.
        counter = Counter[int]()
        counter.subtract(input)
        most_common = (key for (key, _) in counter.most_common(3))
        product = prod(most_common)
        return product


if __name__ == "__main__":
    Day02aSolution().run()
