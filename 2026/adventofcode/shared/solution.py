import sys
from abc import ABC, abstractmethod
from pathlib import Path
from typing import TextIO

import typer

from adventofcode.shared.io import INPUTS_PATH
from adventofcode.shared.mapper.base import Mapper


class Solution[I, O](ABC):
    @property
    @abstractmethod
    def day(self) -> int:
        """
        Returns the day of the solution.
        """

    @property
    @abstractmethod
    def challenge(self) -> int:
        """
        Returns the challenge of the solution.
        """

    @property
    def label(self) -> str:
        """
        Returns the label of the solution.
        """
        return f"day{self.day:02d}-{self.challenge:02d}"

    @property
    def default_input_path(self) -> Path:
        """
        Returns the default input path for the solution.
        """
        return INPUTS_PATH / f"day{self.day:02d}.txt"

    @property
    @abstractmethod
    def input_mapper(self) -> Mapper[str, I]:
        """
        The mapper to map the input to the expected type.
        """

    @property
    @abstractmethod
    def output_mapper(self) -> Mapper[O, str]:
        """
        The mapper to map the output to the expected type.
        """

    @classmethod
    def register_command(cls, app: typer.Typer) -> None:
        """
        Register the command for the solution.

        Args:
            app: The Typer app to register the command to.
        """
        instance = cls()

        @app.command(name=instance.label)
        def command(
            *,
            input: typer.FileText = typer.Option(
                instance.default_input_path,
                allow_dash=True,
                exists=True,
            ),
            output: typer.FileTextWrite = typer.Option(
                "-",
                allow_dash=True,
                exists=True,
            ),
        ) -> None:
            input_file = input if input != "-" else sys.stdin
            output_file = output if output != "-" else sys.stdout
            instance.run(input_file, output_file)

    def run(
        self,
        input: TextIO,
        output: TextIO,
    ) -> None:
        """
        Runs the solution.

        Args:
            input: The input file.
            output: The output file.
        """
        input_text = input.read()
        input_model = self.input_mapper.map(input_text)
        output_model = self.solve(input_model)
        output_text = self.output_mapper.map(output_model)
        if not output_text.endswith("\n"):
            output_text += "\n"
        output.write(output_text)

    @abstractmethod
    def solve(self, input: I) -> O:
        """
        Solves the problem.

        Args:
           input: The input to solve the problem with.

        Returns:
           The output of the problem.
        """
