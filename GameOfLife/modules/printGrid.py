def consoleGrid(w,h,alive,alive_char='O', dead_char='.'):
    for y in range(h):
        for x in range(w):
            if (x,y) in alive:
                print(alive_char, end='')
            else:
                print(dead_char, end='')
        print()