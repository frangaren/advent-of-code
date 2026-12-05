from adventofcode.day03.mapper import StrToForestMapper
from adventofcode.day03.model import Forest
from adventofcode.shared.mapper.any_to_str import AnyToStrMapper
from adventofcode.shared.solution import Solution


class Day03Challenge02Solution(Solution[Forest, int]):
    """A solution for the second challenge of the third day."""

    day = 3
    challenge = 2

    input_mapper = StrToForestMapper()
    output_mapper = AnyToStrMapper()

    def solve(self, input: Forest) -> int:
        max_size = min(input.width, input.height)
        count = 0
        for size in range(1, max_size):
            max_slope = input.height - size
            for slope in range(max_slope):
                for j in range(input.height - size - slope):
                    for i in range(slope, input.width - size):
                        if input.has_square_at(
                            x=i,
                            y=j,
                            size=size,
                            slope=slope,
                        ):
                            count += 1
        return count
