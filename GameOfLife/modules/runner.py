from modules.nextGen import evolver,removeHiddenCells
from modules.printGrid import consoleGrid
from modules.writeToFile import formatForJson,formatGenStates, writeGenData, writeGenStates



def run(width,height,iAlive, gen, inc, alive_char, dead_char):
    genStates = []
    gridStates = ''

    print(f'Generation 0')
    consoleGrid(width,height,iAlive,alive_char, dead_char)
    genStates.append(formatForJson(0,iAlive))
    gridStates += (formatGenStates(width,height,iAlive,0,alive_char,dead_char) + '\n')
    print()

    for g in range(1,gen+1):
        iAlive = evolver(iAlive)
        iAlive = removeHiddenCells(width,height,iAlive)

        # If there are no alive cells left, end the run early
        if not iAlive:
            print(f'No alive cells at generation {g}; ending run early.')
            # record the final (empty) state so output contains the last generation
            genStates.append(formatForJson(g,iAlive))
            gridStates += (formatGenStates(width,height,iAlive,g,alive_char,dead_char) + '\n')
            consoleGrid(width,height,iAlive,alive_char, dead_char)
            print()
            break

        if g % inc == 0:
            print(f'=====Generation {g}=====')
            print(f'Coordinates of currently alive cells are {iAlive}')
            genStates.append(formatForJson(g,iAlive))
            gridStates += (formatGenStates(width,height,iAlive,g,alive_char,dead_char) + '\n')

            consoleGrid(width,height,iAlive,alive_char, dead_char)
            print()
            print('-'*40)
            print()

    writeGenData(genStates)
    writeGenStates(gridStates)
    print('='*40)





