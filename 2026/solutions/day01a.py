from collections import Counter
from collections.abc import Generator
from math import prod
from typing import TextIO

from solutions.shared.solution import Solution

type Input = Generator[int]
type Output = int


class Day01aSolution(Solution[Input, Output]):
    day = "day01a"

    def read_input(self, file: TextIO) -> Input:
        for line in file:
            yield int(line)

    def write_output(self, output: Output, file: TextIO) -> None:
        file.write(f"{output}\n")

    def solve(self, input: Input) -> Output:
        counter = Counter(input)
        most_common = (key for (key, _) in counter.most_common(3))
        product = prod(most_common)
        return product


if __name__ == "__main__":
    Day01aSolution().run()
