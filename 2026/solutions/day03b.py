from typing import TextIO

from solutions.shared.solution import Solution


class Forest:
    __width: int
    __height: int
    __grid: list[list[bool]]

    @property
    def width(self) -> int:
        return self.__width

    @property
    def height(self) -> int:
        return self.__height

    def __init__(self, width: int, height: int) -> None:
        if width <= 0:
            raise ValueError("width must be positive")
        if height <= 0:
            raise ValueError("height must be positive")
        self.__width = width
        self.__height = height
        self.__grid = [[False for _ in range(height)] for _ in range(width)]

    def __assert_bounds(self, x: int, y: int) -> None:
        if x >= self.__width or x < 0:
            raise ValueError(f"x must be between 0 and {self.__width}")
        if y >= self.__height or y < 0:
            raise ValueError(f"y must be between 0 and {self.__height}")

    def add_tree(self, x: int, y: int) -> None:
        self.__assert_bounds(x, y)
        self.__grid[x][y] = True

    def remove_tree(self, x: int, y: int) -> None:
        self.__assert_bounds(x, y)
        self.__grid[x][y] = False

    def is_tree(self, x: int, y: int) -> bool:
        self.__assert_bounds(x, y)
        return self.__grid[x][y]

    def is_square(self, x: int, y: int, size: int, angle: int = 0) -> bool:
        self.__assert_bounds(x, y)
        if size < 1 or size > min(self.__width, self.__height):
            raise ValueError(
                "size must be at least 1 and at most the smallest dimension of the forest"
            )
        return (
            self.is_tree(x, y)
            and self.is_tree(x + size, y + angle)
            and self.is_tree(x + size - angle, y + size + angle)
            and self.is_tree(x - angle, y + size)
        )


type Input = Forest
type Output = int


class Day03bSolution(Solution[Input, Output]):
    day = "day03b"

    def read_input(self, file: TextIO) -> Input:
        lines = [line.strip() for line in file if len(line.strip())]
        height = len(lines)
        width = len(lines[0])
        forest = Forest(width, height)
        for y, line in enumerate(lines):
            for x, char in enumerate(line):
                if char == "#":
                    forest.add_tree(x, y)
        return forest

    def write_output(self, output: Output, file: TextIO) -> None:
        file.write(f"{output}\n")

    def solve(self, input: Input) -> Output:
        return self.count_squares(input)

    def count_squares(self, forest: Forest) -> int:
        max_size = min(forest.width, forest.height)
        count = 0
        for size in range(1, max_size):
            min_angle = 0
            max_angle = forest.height - size
            for angle in range(min_angle, max_angle):
                for j in range(forest.height - size - angle):
                    for i in range(angle, forest.width - size):
                        if forest.is_square(x=i, y=j, size=size, angle=angle):
                            count += 1
        return count


if __name__ == "__main__":
    Day03bSolution().run()
