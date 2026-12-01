from pathlib import Path
from typing import TextIO

ROOT_PATH = Path(__file__).parent.parent.parent


def get_day_resources_path(day: str) -> Path:
    """
    Get the path to the resources for a given day.

    Args:
        day: The day for which to get the resources path.

    Returns:
        The path to the resources for the given day.
    """
    return ROOT_PATH / "resources" / day


def get_day_input_path(day: str) -> Path:
    """
    Get the path to the input file for a given day.

    Args:
        day: The day for which to get the input path.

    Returns:
        The path to the input file for the given day.
    """
    return get_day_resources_path(day) / "input.txt"


def get_day_input(day: str) -> TextIO:
    """
    Get the input file for a given day.

    Args:
        day: The day for which to get the input file.

    Returns:
        The input file for the given day.
    """
    return open(get_day_input_path(day), "r")


def get_day_output_path(day: str) -> Path:
    """
    Get the path to the output file for a given day.

    Args:
        day: The day for which to get the input file.

    Returns:
        The output file for the given day.
    """
    return get_day_resources_path(day) / "output.txt"


def get_day_output(day: str) -> TextIO:
    """
    Get the output file for a given day.

    Args:
        day: The day for which to get the output file.

    Returns:
       The output file for the given day.
    """
    return open(get_day_output_path(day), "w")
