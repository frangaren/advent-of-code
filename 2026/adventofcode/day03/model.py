from enum import Enum


class PlantingSpot(Enum):
    """A planting spot in a forest."""

    EMPTY = 0
    TREE = 1


class Forest:
    """A forest of trees."""

    __width: int
    __height: int
    __planting_spots: list[list[PlantingSpot]]

    @property
    def width(self) -> int:
        """The width of the forest."""
        return self.__width

    @property
    def height(self) -> int:
        """The height of the forest."""
        return self.__height

    def __init__(self, *, width: int, height: int) -> None:
        """
        Initializes the forest.

        Args:
            width: The width of the forest.
            height: The height of the forest.
        """
        if width <= 0:
            raise ValueError("width must be positive")
        if height <= 0:
            raise ValueError("height must be positive")
        self.__width = width
        self.__height = height
        self.__planting_spots = [
            [PlantingSpot.EMPTY for _ in range(height)] for _ in range(width)
        ]

    def __check_position(self, *, x: int, y: int) -> None:
        if x >= self.__width or x < 0:
            raise ValueError(f"x must be between 0 and {self.__width}")
        if y >= self.__height or y < 0:
            raise ValueError(f"y must be between 0 and {self.__height}")

    def plant_tree(self, *, x: int, y: int) -> None:
        """
        Plants a tree at a position.

        Args:
            x: The x coordinate of the position.
            y: The y coordinate of the position.
        """
        self.__check_position(x=x, y=y)
        self.__planting_spots[x][y] = PlantingSpot.TREE

    def cut_tree(self, *, x: int, y: int) -> None:
        """
        Cuts a tree at a position.

        Args:
            x: The x coordinate of the position.
            y: The y coordinate of the position.
        """
        self.__check_position(x=x, y=y)
        self.__planting_spots[x][y] = PlantingSpot.EMPTY

    def has_tree_at(self, *, x: int, y: int) -> bool:
        """
        Checks if there is a tree at a position.

        Args:
            x: The x coordinate of the position.
            y: The y coordinate of the position.
        """
        self.__check_position(x=x, y=y)
        return self.__planting_spots[x][y] == PlantingSpot.TREE

    def has_square_at(
        self,
        *,
        x: int,
        y: int,
        size: int,
        slope: int = 0,
    ) -> bool:
        """
        Checks if there is a square of trees at a position.

        Args:
            x: The x coordinate of the position.
            y: The y coordinate of the position.
            size: The size of the square.
            slope: The slope of the square.

        Returns:
            True if there is a square of trees at the position, False otherwise.
        """
        self.__check_position(x=x, y=y)
        if size < 1 or size > min(self.__width - x - 1, self.__height - y - 1):
            raise ValueError(
                "size must be at least 1 and at most the smallest dimension of the forest"
            )
        if slope < 0 or slope > min(x, self.__height - y - size - 1):
            print(slope, x, y, size, self.__width, self.__height)
            raise ValueError(
                "slope must be at least 0 and at most the smallest dimension of the forest"
            )
        return (
            self.has_tree_at(x=x, y=y)
            and self.has_tree_at(x=x + size, y=y + slope)
            and self.has_tree_at(x=x + size - slope, y=y + size + slope)
            and self.has_tree_at(x=x - slope, y=y + size)
        )
