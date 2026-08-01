queue = [{"state":[["b","l","y","r"],["pi","b","y","l"],["y","r","pu","pi"],["o","m","m","m"],["g","g","o","y"],["o","r","g","o"],["pi","r","pu","g"],["pu","l","b","b"],["l","pi","m","pu"],[],[]], "parent":None}]
depth = (11,4)
colors = []
solved = []
visited = {}
solution = None
for vial in queue[0]["state"]:
    for color in vial:
        if color not in colors:
            colors.append(color)
colors.sort()
for color in colors:
    solved.append((color,)*depth[1])
solved = tuple(solved) #solution assuming full vial of each color is the solution

def normalize(state):
    normalized = [tuple(l) for l in state if l]
    normalized.sort()
    return tuple(normalized)

visited[normalize(queue[0]["state"])] = queue[0]

def copy_state(state):
    return {"state": [list(vial) for vial in state["state"]],"parent": state["parent"]}

def move(state):
    for vial in range(depth[0]):
        if len(state["state"][vial]) > 0:
            for other_vial in range(depth[0]):
                if other_vial != vial and len(state["state"][other_vial]) != depth[1]:
                    if len(state["state"][other_vial]) == 0 or state["state"][vial][-1] == state["state"][other_vial][-1]:
                        n = 0
                        for i in range(-1,-(depth[1]-len(state["state"][other_vial]))-1,-1):
                            if -i > len(state["state"][vial]):
                                break
                            elif state["state"][vial][i] == state["state"][vial][-1]:
                                n += 1
                            else:
                                break
                            if n > 0:
                                next_state = copy_state(state)
                        for i in range(n):
                            next_state["state"][other_vial].append(next_state["state"][vial].pop())
                        if normalize(next_state["state"]) not in visited:
                            next_state["parent"] = normalize(state["state"])
                            visited[normalize(next_state["state"])] = next_state
                            if normalize(next_state["state"]) == solved:
                                return normalize(next_state["state"])
                            queue.append(next_state)
    queue.pop(0)
    if len(queue) == 0:
        return "no solution"

while not solution:
    solution = move(queue[0])
if solution  == "no solution":
    print(solution)
queue = []
while solution:
    queue.append(visited[solution]["state"])
    solution = visited[solution]["parent"]
queue.reverse()
for state in range(1,len(queue)):
    move = [None,None]
    for vial in range(depth[0]):
        if len(queue[state][vial]) < len(queue[state-1][vial]):
            move[0] = vial+1
        elif len(queue[state][vial]) > len(queue[state-1][vial]):
            move[1] = vial+1
        if move[0] and move[1]:
            print(str(move[0]) + " --> " + str(move[1]))
            input()
            break