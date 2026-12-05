from enum import Enum

from adventofcode.shared.mapper.base import Mapper


class StrToEnumMapper[T: Enum](Mapper[str, T]):
    """Maps an string to an Enum."""

    __mapping: dict[str, T]
    __case_sensitive: bool

    def __init__(
        self,
        mapping: dict[str, T],
        *,
        case_sensitive: bool = True,
    ) -> None:
        """
        Initializes the mapper.

        Args:
            mapping: The mapping from string to enum.
            case_sensitive: Whether the mapping is case sensitive
        """
        self.__case_sensitive = case_sensitive
        if not case_sensitive:
            mapping = {key.lower(): value for key, value in mapping.items()}
        self.__mapping = mapping

    def map(self, input: str) -> T:
        if not self.__case_sensitive:
            input = input.lower()
        if input not in self.__mapping:
            raise ValueError(f"`{input}` is not a valid enumeration value")
        return self.__mapping[input]
