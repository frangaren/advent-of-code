from adventofcode.day02.mapper import StrToRouteMapper
from adventofcode.day02.model import Route
from adventofcode.shared.mapper.any_to_str import AnyToStrMapper
from adventofcode.shared.solution import Solution


class Day02Challenge01Solution(Solution[Route, int]):
    """A solution for the first challenge of the second day."""

    day = 2
    challenge = 1

    input_mapper = StrToRouteMapper()
    output_mapper = AnyToStrMapper()

    def solve(self, input: Route) -> int:
        return input.compute_distance()
