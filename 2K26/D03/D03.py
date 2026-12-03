FILE_NAME="input"
forest = open(FILE_NAME,"r").read().split()
max_size = len(forest)

def invoke(func):
    func()
    return func

class Point:
    def __init__(self,x:int,y:int):
        self.x = x
        self.y = y
    def __str__(self):
        return f'({self.x};{self.y})'

@invoke
def silver():
    count = 0
    for y in range(max_size):
        for x in range(max_size):
            UL = Point(x,y) # up left point
            for n in range(1,max_size):
                if x+n>=max_size or y+n>=max_size: continue
                UR = Point(x,y+n) # up right
                BL = Point(x+n,y) # bottom left
                BR = Point(x+n,y+n) #bottom right
                if forest[UL.y][UL.x]=="#" and forest[UR.y][UR.x]=="#" \
                and forest[BL.y][BL.x]=="#" and forest[BR.y][BR.x]=="#": count += 1
    print(count)

@invoke
def gold():

    def check_point(p: Point):
        if p.x < 0 or p.x >= max_size: return False
        if p.y < 0 or p.y >= max_size: return False
        if forest[p.y][p.x] != "#": return False
        return True

    count = 0 
    for P1 in ( Point(x,y) for y in range(max_size) for x in range(max_size) ):
        if not check_point(P1): continue
        for P2 in ( Point(x,y) for x in range(P1.x+1,max_size) for y in range(P1.y,max_size) ):
            if not check_point(P2): continue
            delta_x = P2.x - P1.x
            delta_y = P2.y - P1.y
            P3 = Point(P2.x - delta_y, P2.y + delta_x)
            if not check_point(P3): continue
            P4 = Point(P1.x - delta_y, P1.y + delta_x)
            if not check_point(P4): continue
            count += 1
    print(count)