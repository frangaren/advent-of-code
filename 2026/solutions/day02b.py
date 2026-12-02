from collections.abc import Generator, Iterable
from enum import Enum
from typing import Self, TextIO

from solutions.shared.solution import Solution


class Waypoint(Enum):
    RED = 0
    ORANGE = 1
    YELLOW = 2
    GREEN = 3
    BLUE = 4
    VIOLET = 5

    @classmethod
    def from_letter(cls, letter: str) -> "Waypoint":
        letter_to_waypoint = {
            "r": cls.RED,
            "o": cls.ORANGE,
            "y": cls.YELLOW,
            "g": cls.GREEN,
            "b": cls.BLUE,
            "v": cls.VIOLET,
        }
        letter = letter.lower()
        if letter not in letter_to_waypoint:
            raise ValueError(f"Unknown waypoint letter: {letter}")
        return letter_to_waypoint[letter]

    def distance_to(self, other: Self) -> int:
        distance = other.value - self.value
        if distance <= 0:
            distance += 6
        return distance

    def to_letter(self) -> str:
        waypoint_to_letter = {
            self.RED: "r",
            self.ORANGE: "o",
            self.YELLOW: "y",
            self.GREEN: "g",
            self.BLUE: "b",
            self.VIOLET: "v",
        }
        return waypoint_to_letter[self]


type Input = Generator[Waypoint]
type Output = int


class Day02bSolution(Solution[Input, Output]):
    day = "day02b"

    def read_input(self, file: TextIO) -> Input:
        program = file.read().strip()
        for letter in program:
            yield Waypoint.from_letter(letter)

    def write_output(self, output: Output, file: TextIO) -> None:
        file.write(f"{output}\n")

    def solve(self, input: Input) -> Output:
        maximized_program = self.maximize_path(input)
        maximized_path_length = self.compute_path_length(maximized_program)
        return maximized_path_length

    def maximize_path(self, program: Iterable[Waypoint]) -> Iterable[Waypoint]:
        program = list(program)
        program.sort(key=lambda waypoint: -Waypoint.RED.distance_to(waypoint))
        return program

    def compute_path_length(self, program: Iterable[Waypoint]) -> int:
        current_positon = Waypoint.RED
        path_length = 0
        for waypoint in program:
            path_length += current_positon.distance_to(waypoint)
            current_positon = waypoint
        return path_length


if __name__ == "__main__":
    Day02bSolution().run()
