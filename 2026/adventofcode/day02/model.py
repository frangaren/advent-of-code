from collections.abc import Iterable, MutableSequence
from enum import Enum
from typing import Self, cast, overload


class Waypoint(Enum):
    """A waypoint"""

    RED = 0
    ORANGE = 1
    YELLOW = 2
    GREEN = 3
    BLUE = 4
    VIOLET = 5

    def compute_distance_to(self, other: Self) -> int:
        """
        Computes the distance from this waypoint to another one.

        Args:
            other: The other waypoint.

        Returns:
            The distance.
        """
        distance = other.value - self.value
        if distance <= 0:
            distance += 6
        return distance


class Route(MutableSequence[Waypoint]):
    """A sequence on waypoints"""

    __waypoints: list[Waypoint]

    def __init__(
        self,
        iterable: Iterable[Waypoint] = (),
    ) -> None:
        self.__waypoints = list(iterable)

    @overload
    def __getitem__(self, index: int) -> Waypoint: ...

    @overload
    def __getitem__(self, index: slice) -> "Route": ...

    def __getitem__(self, index: int | slice) -> "Waypoint | Route":
        if isinstance(index, slice):
            return Route(self.__waypoints[index])
        return self.__waypoints[index]

    @overload
    def __setitem__(self, index: int, value: Waypoint) -> None: ...

    @overload
    def __setitem__(self, index: slice, value: Iterable[Waypoint]) -> None: ...

    def __setitem__(
        self, index: int | slice, value: Waypoint | Iterable[Waypoint]
    ) -> None:
        if isinstance(index, slice):
            self.__waypoints[index] = cast(Iterable[Waypoint], value)
            return
        self.__waypoints[index] = cast(Waypoint, value)

    def __delitem__(self, index: int | slice) -> None:
        del self.__waypoints[index]

    def insert(self, index: int, waypoint: Waypoint) -> None:
        self.__waypoints.insert(index, waypoint)

    def __len__(self) -> int:
        return len(self.__waypoints)

    def compute_distance(self) -> int:
        """
        Computes the distance of the route.

        Returns:
            The distance of the route.
        """
        current_waypoint = self.__waypoints[0]
        total_distance = 0
        for waypoint in self.__waypoints[1:]:
            total_distance += current_waypoint.compute_distance_to(waypoint)
            current_waypoint = waypoint
        return total_distance

    def maximize(self) -> "Route":
        """
        Maximizes the path by reordering the waypoints after the starting one.

        Returns:
            A new route with the same waypoints but maximized distance.
        """
        start = self.__waypoints[0]
        other_waypoints = self.__waypoints[1:]
        other_waypoints.sort(
            key=lambda waypoint: start.compute_distance_to(waypoint),
            reverse=True,
        )
        route = Route((start,))
        route.extend(other_waypoints)
        return route
