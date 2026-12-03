FILE_NAME="tests/t7"
forest = open(FILE_NAME,"r").read().split()
max_size = len(forest)

def invoke(func):
    func()
    return func

class Point:
    def __init__(self,x:int,y:int):
        self.x = x
        self.y = y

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
    for x1 in range(max_size):
        for y1 in range(max_size):
            P1 = Point(x1,y1)
            if not check_point(P1): continue
            for x2 in range(x1,max_size):
                for y2 in range(y1,max_size):
                    P2 = Point(x2,y2)
                    if not check_point(P2): continue    
                    delta_x = x2 - x1
                    delta_y = y2 - y1
                    P3 = Point(x2+delta_y,y2-delta_y)
                    if not check_point(P3): continue    
                    P4 = Point(x1-delta_y,y1+delta_x)   
                    if not check_point(P4): continue    
                    count += 1
    print(count)