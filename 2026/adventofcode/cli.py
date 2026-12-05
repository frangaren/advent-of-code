import typer

from adventofcode.day01.challenge01 import Day01Challenge01Solution
from adventofcode.day01.challenge02 import Day01Challenge02Solution
from adventofcode.day02.challenge01 import Day02Challenge01Solution
from adventofcode.day02.challenge02 import Day02Challenge02Solution
from adventofcode.day03.challenge01 import Day03Challenge01Solution
from adventofcode.day03.challenge02 import Day03Challenge02Solution

app = typer.Typer()

Day01Challenge01Solution.register_command(app)
Day01Challenge02Solution.register_command(app)
Day02Challenge01Solution.register_command(app)
Day02Challenge02Solution.register_command(app)
Day03Challenge01Solution.register_command(app)
Day03Challenge02Solution.register_command(app)

if __name__ == "__main__":
    app()
