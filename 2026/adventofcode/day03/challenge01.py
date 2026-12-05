from adventofcode.day03.mapper import StrToForestMapper
from adventofcode.day03.model import Forest
from adventofcode.shared.mapper.any_to_str import AnyToStrMapper
from adventofcode.shared.solution import Solution


class Day03Challenge01Solution(Solution[Forest, int]):
    """A solution for the first challenge of the third day."""

    day = 3
    challenge = 1

    input_mapper = StrToForestMapper()
    output_mapper = AnyToStrMapper()

    def solve(self, input: Forest) -> int:
        max_size = min(input.width, input.height)
        count = 0
        for size in range(1, max_size):
            for j in range(input.height - size):
                for i in range(input.width - size):
                    if input.has_square_at(x=i, y=j, size=size):
                        count += 1
        return count
