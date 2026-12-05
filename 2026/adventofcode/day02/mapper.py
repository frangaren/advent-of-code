from adventofcode.day02.model import Route, Waypoint
from adventofcode.shared.mapper.base import Mapper
from adventofcode.shared.mapper.str_to_enum import StrToEnumMapper
from adventofcode.shared.mapper.str_to_generator import StrToGeneratorMapper

WAYPOINT_MAPPING = {
    "r": Waypoint.RED,
    "o": Waypoint.ORANGE,
    "y": Waypoint.YELLOW,
    "g": Waypoint.GREEN,
    "b": Waypoint.BLUE,
    "v": Waypoint.VIOLET,
}


class StrToRouteMapper(Mapper[str, Route]):
    """Maps a string to a Route."""

    __delegate: StrToGeneratorMapper[Waypoint] = StrToGeneratorMapper(
        StrToEnumMapper(WAYPOINT_MAPPING),
        separator="",
    )

    __initial_waypoint: Waypoint | None

    def __init__(self, initial_waypoint: Waypoint | None = Waypoint.RED) -> None:
        self.__initial_waypoint = initial_waypoint

    def map(self, input: str) -> Route:
        route = Route()
        if self.__initial_waypoint is not None:
            route.append(self.__initial_waypoint)
        route.extend(self.__delegate.map(input))
        return route
