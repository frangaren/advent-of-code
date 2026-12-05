from adventofcode.shared.mapper.base import Mapper


class StrToIntMapper(Mapper[str, int]):
    """A mapper from strings to integers."""

    def map(self, input: str) -> int:
        return int(input)
