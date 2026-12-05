from collections import Counter
from collections.abc import Generator
from math import prod

from adventofcode.day01.mapper import StrToIdMapper
from adventofcode.day01.model import Id
from adventofcode.shared.mapper.any_to_str import AnyToStrMapper
from adventofcode.shared.mapper.str_to_generator import StrToGeneratorMapper
from adventofcode.shared.solution import Solution


class Day01Challenge01Solution(Solution[Generator[Id], int]):
    """A solution for the first challenge of the first day."""

    day = 1
    challenge = 1

    input_mapper = StrToGeneratorMapper(StrToIdMapper())
    output_mapper = AnyToStrMapper()

    def solve(self, input: Generator[Id]) -> int:
        counter = Counter(input)
        most_common = (id for (id, _) in counter.most_common(3))
        product = prod(most_common)
        return product
