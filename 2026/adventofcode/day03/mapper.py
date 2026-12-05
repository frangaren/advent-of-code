from collections.abc import Generator

from adventofcode.day03.model import Forest, PlantingSpot
from adventofcode.shared.mapper.base import Mapper
from adventofcode.shared.mapper.str_to_enum import StrToEnumMapper
from adventofcode.shared.mapper.str_to_generator import StrToGeneratorMapper

PLANTING_SPOT_MAPPING = {
    "#": PlantingSpot.TREE,
    ".": PlantingSpot.EMPTY,
}


class StrToForestMapper(Mapper[str, Forest]):
    """Maps a string to a Forest."""

    __delegate: StrToGeneratorMapper[Generator[PlantingSpot]] = StrToGeneratorMapper(
        StrToGeneratorMapper(
            StrToEnumMapper(PLANTING_SPOT_MAPPING),
            separator="",
        ),
        separator="\n",
    )

    def map(self, input: str) -> Forest:
        planting_spots = [[spot for spot in row] for row in self.__delegate.map(input)]
        forest = Forest(
            width=len(planting_spots[0]),
            height=len(planting_spots),
        )
        for y, row in enumerate(planting_spots):
            for x, tree in enumerate(row):
                if tree == PlantingSpot.TREE:
                    forest.plant_tree(x=x, y=y)
        return forest
