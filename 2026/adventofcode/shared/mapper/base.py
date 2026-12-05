from abc import ABC, abstractmethod


class Mapper[I, O](ABC):
    """
    An object that transforms an object from an input representation into a
    different output representation.
    """

    @abstractmethod
    def map(self, input: I) -> O:
        """
        Transforms an object from an input representation into a different
        output representation.

        Args:
            input: The object to transform.

        Returns:
            The transformed object.
        """
