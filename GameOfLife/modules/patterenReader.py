import json
from typing import Any, Dict, List, Tuple

class Pattern:
    """ Class read and validate the json data"""
    def __init__(self, file_path="pattern.json"):
        self.file_path = file_path
        self.width, self.height, self.alive_cells = self.load_data()

    def load_data(self):
        # Load grid data from a JSON file
        try:
            with open(self.file_path, "r") as file:
                raw = json.load(file)
        except FileNotFoundError:
            print(f'{self.file_path} was not found, instead pattern is width:5, height:5 and alive_cells [[1,3],[2,3],[3,3]]')
            raw = {"width": 5, "height": 5, "alive_cells": [[1,2], [2,2], [3,2]]}

        return self.validateData(raw)

    def validateData(self,raw):
        """Gotten by asking Copilot
                {
                "width": 6,
                "height": 6,
                "alive_cells": [[3,4], [4,4], [5,4]]
                }

                Some ways to validate this to make sure that width and height is  non-negative ints
                And the alive cells are in the form of [[n,n],[n,n],[],[]] and the numbers are int
        """

        if not isinstance(raw, dict):
            raise TypeError("Input must be a JSON object / Python dict.")

        # width & height
        for key in ("width", "height"):
            if key not in raw:
                raise KeyError(f"Missing required key: '{key}'")
            val = raw[key]
            if not isinstance(val, int):
                # reject floats and strings to keep strictness, convert if desired
                raise TypeError(f"'{key}' must be an integer, got {type(val).__name__}")
            if val < 0:
                raise ValueError(f"'{key}' must be non-negative")

        width = raw["width"]
        height = raw["height"]

        # alive_cells
        a = raw['alive_cells']
        if not isinstance(a, List):
            raise TypeError("'alive_cells' must be a list of [x, y] pairs")

        normalized: List[Tuple[int, int]] = []
        for i, cell in enumerate(a):
            if not isinstance(cell, (List, Tuple)):
                raise TypeError(f"alive_cells[{i}] must be a list or tuple of two integers")
            if len(cell) != 2:
                raise ValueError(f"alive_cells[{i}] must contain exactly two elements (x, y)")
            x, y = cell
            if not isinstance(x, int) or not isinstance(y, int):
                raise TypeError(f"Coordinates in alive_cells[{i}] must be integers (got {type(x).__name__}, {type(y).__name__})")
            if not (0 <= x < width and 0 <= y < height):
                raise ValueError(f"alive_cells[{i}] ({x}, {y}) out of bounds for width={width}, height={height}")
            normalized.append((x, y))

        return width, height, normalized