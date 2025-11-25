import json


def formatGenData(gen,aliveCells):
    # Convert set of tuples to a stable list-of-lists (sort for deterministic order)
    alive_list = [list(t) for t in sorted(aliveCells)]

    compact_cells = json.dumps(alive_list, separators=(',', ':'))

    gen_occurrence = {
        "generation": gen,
        "alive_cells": compact_cells
        }

    return gen_occurrence


def writeGenData(data, file_path = 'genData.json'):
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, separators=(",", ": "))

def formatGenStates(w, h, alive, gen, alive_char, dead_char):
    alive_set = set(alive)  # ensure O(1) membership
    box = ''

    box += (f'===== Generation {gen} =====' + '\n')
    for y in range(h):
        # build one line and write it (faster than many small writes)
        line = ''.join(alive_char if (x, y) in alive_set else dead_char
                        for x in range(w))
        box += (line + '\n')

    return box
    print(box)

def writeGenStates(stateString, file_path = 'gridStates.txt'):
    text = "".join(stateString)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text)