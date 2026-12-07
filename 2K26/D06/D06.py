import re

def parse(file="input"):
    data = open(file,"r").read()
    nodes = set( re.split(r"[\n\-,]",data) )
    size = len(nodes)
    neighbours = [ [False]*size*2 for _ in range(size*2) ]
    for line in data.split():
        n,arr = line.split('-')
        n = int(n)
        for el in list(map(int,arr.split(','))):
            neighbours[n][el] = True
            neighbours[el][n] = True
    return nodes,neighbours

def create_grid(nodes,neighbours):

    size = int(len(nodes)**(1/2))

    def get_neighbours(id):
        res = []
        for n,val in enumerate(neighbours[id]):
            if val: res.append(n)
        return res

    from collections import deque
    def get_path(start, end):
        queue = deque([(start, [start])])
        seen = {start}
        while queue:
            curr, path = queue.popleft()
            if curr == end: return path
            if len(path) >= size: continue
            for n in get_neighbours(curr):
                if n in seen: continue
                if len(get_neighbours(n)) == 4: continue
                seen.add(n)
                queue.append((n, path + [n]))
        return None

    def remove_node(id):
        for i in range(len(neighbours)):
            neighbours[id][i] = False
            neighbours[i][id] = False

    # find innitial top corrners
    init_corrners = []
    for id,row in enumerate(neighbours):
        if sum(row) == 2: init_corrners.append(id)
    a,b = (init_corrners[0],init_corrners[1]) if get_path(init_corrners[0],init_corrners[1]) is not None else (init_corrners[0],init_corrners[2])

    grid = []
    for _ in range(size):
        path = get_path(a,b)
        grid.append(path)
        if(_+1!=size):
            a = (set(get_neighbours(a)) - set(path)).pop()
            b = (set(get_neighbours(b)) - set(path)).pop()
        for id in path: remove_node(id)       

    return grid

nodes,neighbours = parse() #"example"
grid = create_grid(nodes,neighbours)


# GTP BELLOW
import numpy as np

POINTS = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35)
}

# Znajdź pozycje punktów w gridzie (wiersz, kolumna)
positions = {}

for y, row in enumerate(grid):
    for x, node in enumerate(row):
        if node in POINTS:
            positions[node] = (x, y)

# Wyznacz transformację
A = np.array([
    [positions[1][0], positions[1][1], 1],
    [positions[2][0], positions[2][1], 1],
    [positions[3][0], positions[3][1], 1]
])

B = np.array([POINTS[1], POINTS[2], POINTS[3]])

transform = np.linalg.solve(A, B)

# Przekształć wszystkie punkty
coords = {}

for y, row in enumerate(grid):
    for x, node in enumerate(row):
        coords[node] = np.array([x, y, 1]) @ transform

print("ID 2026:", coords[2026])
