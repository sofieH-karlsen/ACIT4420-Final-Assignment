from modules.nextGen import evolver,removeHiddenCells
from modules.printGrid import consoleGrid
from modules.writeToFile import formatGenData,formatGenStates, writeGenData, writeGenStates



def run(width,height,iAlive, gen, inc, alive_char = 'O', dead_char = '.'):
    genData = []
    gridStates = ''

    print(f'=====Generation 0 =====')
    consoleGrid(width,height,iAlive,alive_char, dead_char)
    genData.append(formatGenData(0,iAlive))
    gridStates += (formatGenStates(width,height,iAlive,0,alive_char,dead_char) + '\n')
    print()

    for g in range(1,gen+1):
        iAlive = evolver(iAlive)
        iAlive = removeHiddenCells(width,height,iAlive)

        genData.append(formatGenData(g,iAlive))
        gridStates += (formatGenStates(width,height,iAlive,g,alive_char,dead_char) + '\n')

        # If there are no alive cells left, end the run early
        if not iAlive:
            print(f'No alive cells at generation {g}; ending run early.')
            # print the final (empty) state so output contains the last generation
            consoleGrid(width,height,iAlive,alive_char, dead_char)
            print()
            break

        if g % inc == 0:
            print(f'=====Generation {g}=====')

            consoleGrid(width,height,iAlive,alive_char, dead_char)
            print()

    writeGenData(genData)
    writeGenStates(gridStates)
    print('='*40)





