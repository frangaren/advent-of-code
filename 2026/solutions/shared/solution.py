from abc import ABC, abstractmethod
from typing import TextIO

from solutions.shared.io import get_day_input, get_day_output


class Solution[I, O](ABC):
    day: str

    def run(self) -> None:
        """
        Runs the solution.
        """
        with (
            get_day_input(self.day) as input_file,
            get_day_output(self.day) as output_file,
        ):
            input = self.read_input(input_file)
            output = self.solve(input)
            self.write_output(output, output_file)

    @abstractmethod
    def read_input(self, file: TextIO) -> I:
        """
        Reads the input from the given file.

        Args:
            file: The file to read the input from.

        Returns:
            The input read from the file.
        """

    @abstractmethod
    def write_output(self, output: O, file: TextIO) -> None:
        """
        Writes the output to the given file.

        Args:
            ouptut: The output to write to the file.
            file: The file to write the output to.

        Returns:
            The output written to the file.
        """

    @abstractmethod
    def solve(self, input: I) -> O:
        """
        Solves the problem.

        Args:
           input: The input to solve the problem with.

        Returns:
           The output of the problem.
        """
