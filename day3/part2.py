squares = 0

with open("input.txt", "r") as f:
    map = f.readlines()
    width = len(map[0].strip('\n'))
    height = len(map)
    
    for i in range(1,min(width, height)):
        for x in range(width-i):
            for y in range(height-i):
                for r in range(i):
                    if (map[y][x+r]     == '#' and
                        map[y+i-r][x]   == '#' and
                        map[y+r][x+i]   == '#' and
                        map[y+i][x+i-r] == '#'):
                        squares += 1

print(squares)