import argparse

from modules.patterenReader import Pattern
from modules.runner import run

def build_parser():
    parser = argparse.ArgumentParser(description="Game of Life CLI tool")

    # arguments
    parser.add_argument('generations', type=int, help='The number of generations the game runs for')
    parser.add_argument('increments', type=int, help='Increments for when it prints grid in the terminal')

    return parser

def main():
    parser = build_parser()
    args = parser.parse_args()


    # Validating the arguments
    if not (0 <= args.generations):
        parser.error(f"{args.generations} is not a positive number")
    if not (0 <= args.increments):
        parser.error(f"{args.increments} is not a positive number")
    if (args.increments > args.generations):
        parser.error(f"The increments({args.increments}) can not be bigger than the number of generations({args.generations})")


    input = Pattern()

    alive = '♡'  # The character representing a living cell.
    dead = '.' # The character representing a dead cell.

    width = input.width
    height = input.height

    alive_cells = input.alive_cells

    generations = args.generations
    increment = args.increments

    run(width, height,alive_cells,generations,increment,alive,dead)


if __name__ == "__main__":
    main()