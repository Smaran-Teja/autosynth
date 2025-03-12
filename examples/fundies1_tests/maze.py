from dataclasses import dataclass

from synth.lib.synthfunc import synthfunc
from synth.lib.synthdepend import *
from synth.lib.synthexpect import *

@dataclass(frozen=True)
class Cell:
  """
  Represents a Cell in a maze, which has three possibly values: "empty", "blocked", "player", "goal"
  """
  value: str

@dataclass(frozen=True)
class Maze:
    """
    Represents a maze as a 2D tuple of Cells
    """
    cells : tuple


@synthfunc
@synthdepend(Cell, Maze)
@synthexpect(0, Maze(tuple()))
@synthexpect(2, Maze(((Cell("empty"),Cell("empty")), (Cell("empty"),Cell("empty")))))
def empty_maze(dimension : int):
    """
    creates an empty maze with width & height of the given input dimension
    """
    pass

@synthfunc
@synthdepend(Cell)
@synthexpect(Cell("empty"), " ")
@synthexpect(Cell("blocked"), "X")
@synthexpect(Cell("person"), "P")
@synthexpect(Cell("goal"), "G")
def render_cell(cell : Cell) -> str:
    """
    turns a Cell into a string
    """
    pass

@synthfunc
@synthdepend(Maze, render_cell)
@synthexpect(Maze(((Cell("empty"), Cell("blocked"), Cell("person")),
                   (Cell("goal"), Cell("blocked"), Cell("blocked")))), " XP\nGXX")
def render_maze(maze : Maze) -> str:
    """ turns a Maze into a string, rendering row by row """
    pass

@synthfunc
@synthdepend(Cell, render_cell)
@synthexpect(" ",Cell("empty"))
@synthexpect("X", Cell("blocked"))
@synthexpect("P", Cell("person"))
@synthexpect("G", Cell("goal"))
def parse_cell(s : str) -> Cell:
    """ does the inverse of render_cell """
    pass

@synthfunc
@synthdepend(Maze, render_maze, parse_cell)
@synthexpect(" XP\nGXX",
             Maze(((Cell("empty"), Cell("blocked"), Cell("person")),
                   (Cell("goal"), Cell("blocked"), Cell("blocked")))))
def parse_maze(s : str) -> Maze:
    """ does inverse of render_maze """
    pass


@synthfunc
@synthdepend(Cell, Maze)
@synthexpect(parse_maze("P  G"), True)
@synthexpect(parse_maze("P X G"), False)
@synthexpect(parse_maze("P X G\n     "), True)
@synthexpect(parse_maze("P X G\n  X  "), False)
@synthexpect(parse_maze("  X G\n     "), False)
@synthexpect(parse_maze("P X  \n     "), False)
def path_exists(m : Maze) -> bool:
    """ returns whether a path exists from the person to the goal """
    pass

def true_fun(x):
    return True

@synthfunc
@synthdepend(Cell, Maze)
@synthexpect(empty_maze(3), Cell("person"), true_fun)
@synthexpect(parse_maze("  X G\n     "), Cell("person"), path_exists)
def add_random(maze : Maze, cell : Cell):
    """ adds a non-empty cell to a random empty place on the maze, using the standard random module """
    pass

@synthfunc
@synthdepend(Cell, Maze)
@synthdepend(empty_maze, add_random, path_exists)
@synthexpect(3, path_exists)
@synthexpect(5, path_exists)
def generate_grid(dimension : int):
    """generates an empty grid and then places a person, a goal, and enough
    blocked cells to cover half the grid. ensures that a path_exists at end. """
    pass
