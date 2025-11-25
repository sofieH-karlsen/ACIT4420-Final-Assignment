import collections

def evolver(cells_alive):
    # Evolving the grid to the next gen. which will check the currently alive cells and their neighbors to determine the next generation of alive cells.
    neighbors = ( # represents the difference between target cell and neighbours
        (-1, -1),  # Above left
        (-1, 0),  # Above
        (-1, 1),  # Above right
        (0, -1),  # Left
        (0, 1),  # Right
        (1, -1),  # Below left
        (1, 0),  # Below
        (1, 1),  # Below right
    )

    num_neighbors = collections.defaultdict(int) # subclass of dict https://www.geeksforgeeks.org/python/defaultdict-in-python/ (when asked for a possible solution to me often getting a key error)

    for x, y in cells_alive: # Rum loop over the currently alive cells, to determine the next gen of alive cells
        for diffX, diffY in neighbors: # loop over the diff in target and neighbour - to know how many alive neighbours for both living and dead cells
            num_neighbors[(x + diffX, y + diffY)] += 1

    alive = cells_alive

    stay_alive = set() # set for the cells that are alive and will stay alive next gen
    for cell, num in num_neighbors.items():
        if cell in alive: # check if cell is alive
            if num == 2 or num == 3: # if alive check if it has 2 or 3 alive neighbours
                stay_alive.add(cell) # if both true add to set

    come_alive = set() # set for the cells that are dead and will become alive next gen
    for cell, num in num_neighbors.items():
        if cell not in alive: # check if cell is dead
            if num == 3: # if dead, check if 3 has 3 alive neighouts
                come_alive.add(cell) # if both true add to set

    alive_cells = stay_alive | come_alive # Update the set of alive cells with the union of cells in both stay- and come-alive sets (adding all the cells from both of them but no duplicates)

    return alive_cells

def removeHiddenCells(w,h,cells_alive):
    cells = set()
    for cell in cells_alive:
        x,y = cell
        if (0 <= x < w and 0 <= y < h):
            cells.add(cell)

    if (cells_alive - cells):
        print(cells_alive - cells)

    return cells
