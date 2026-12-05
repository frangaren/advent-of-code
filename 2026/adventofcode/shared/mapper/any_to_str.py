from typing import Any

from adventofcode.shared.mapper.base import Mapper


class AnyToStrMapper(Mapper[Any, str]):
    """A mapper from any type to strings."""

    def map(self, input: Any) -> str:
        return str(input)
