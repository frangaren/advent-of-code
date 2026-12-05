from collections.abc import Generator

from adventofcode.shared.mapper.base import Mapper


class StrToGeneratorMapper[T](Mapper[str, Generator[T]]):
    """
    A mapper that maps a string to a generator of elements of type T.
    """

    __element_mapper: Mapper[str, T]
    __separator: str | None
    __strip: bool

    def __init__(
        self,
        element_mapper: Mapper[str, T],
        *,
        separator: str | None = "\n",
        strip: bool = True,
    ) -> None:
        """
        Initializes the mapper.

        Args:
            element_mapper: The mapper to use to map each line to an element of
                type T.
            separator: The separator to use to split the input string into
                elements.
            strip: Whether to strip the input string before splitting it.
        """
        self.__element_mapper = element_mapper
        self.__separator = separator
        self.__strip = strip

    def map(self, input: str) -> Generator[T]:
        if self.__strip:
            input = input.strip()
        if self.__separator == "":
            elements = input
        else:
            elements = input.split(self.__separator)
        for element in elements:
            yield self.__element_mapper.map(element)
