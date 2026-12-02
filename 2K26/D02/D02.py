INPUT_FILE="input"
robot_program=open(INPUT_FILE).read()
ORDER = "roygbv"

# PART 1
def waypoints_dist(start,end):
    s = ORDER.index(start)
    e = ORDER.index(end)
    return ( e - s ) if s < e else ( len(ORDER) - s + e )

def dist_matrix():
    print('s\\e\t'+'\t'.join(ORDER))
    for s in ORDER:
        print(s,end="\t")
        for e in ORDER: print(waypoints_dist(s,e),end="\t")
        print()

def travel_dist(program: str):
    total_dist = 0
    prev = 'r'
    for waypoint in program:
        total_dist += waypoints_dist(prev,waypoint)
        prev = waypoint
    return total_dist

dist_matrix()
print("PROGRAM DISTANCE:",travel_dist(robot_program))

# PART 2
def next_opt(curr, waypoints):
    opt_key,opt_val = None,0
    for wp in waypoints:
        d = waypoints_dist(curr,wp)
        if d>opt_val: opt_key,opt_val=wp,d
    return opt_key,opt_val

available = set(robot_program)
wp_counts = { waypoint: robot_program.count(waypoint) for waypoint in available }
total_dist = 0
curr = 'r'
while available:
    next,dist = next_opt(curr,available)
    total_dist += dist + (wp_counts[next]-1)*6
    available.remove(next)
    print(f"\t({curr}→{next}): {dist}\t|\t({next}→{next})×{wp_counts[next]-1}: {(wp_counts[next]-1)*6}\t\t|\ttotal: {total_dist}")
    curr = next
print('MAX DISTANCE:',total_dist)



