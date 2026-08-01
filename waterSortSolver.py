class State:
	"""
	Represents a state in the water sort puzzle.
	Stores the current vial configuration, the previous state,
	and the move used to reach this configuration.
	"""
	def __init__(self,vials,parent=None,move=None):
		"""
		Creates a new puzzle state.

		Args:
			vials: A 2d array of strings representing the vials in this state
			parent: The previous State object
			move: A tuple containing the source and destination vial
		"""
		self.vials = vials
		self.parent = parent
		self.move = move

	def normalized(self):
		"""
		Return a hashable representation of the state.
		Removes empty vials and sorts the remaining vials so that
		equivalent states with different vial ordering are treated
		as the same state.
		"""
		arr = [tuple(vial) for vial in self.vials if vial]
		arr.sort()
		return tuple(arr)
		
queue = []
visited = set()
state = State([])
depth = int(input("Vial depth: "))
n = int(input("Number of vials: "))
print("Enter the vials\nSeparate colors with spaces\nBottom ---> Top")

colors = {}
for i in range(n): #getting input for vial i
	new_vial = input(f"Vial {i+1}: ").split()
		
	if (len(new_vial) > depth):
		exit("Incorrect vial depth.")
	state.vials.append(new_vial)
	
	for c in new_vial:
		if (c not in colors):
			colors[c] = 1
		else:
			colors[c]+=1
			
solution = []
for c in colors:
	for i in range(colors[c]//depth):
		solution.append([c]*depth) #full vials
	if (colors[c]%depth > 0):
		solution.append([c]*(colors[c]%depth)) #partial vials
solution = State(solution).normalized()
del colors
if (len(solution) > n):
	exit("There are more colors than vials.")

def generate_states(state):
	"""
	Generates all valid moves from this state.
	Adds unvisited states to the BFS queue and
	returns the solution state if found.
	"""
	for i in range(n):
		vial = state.vials[i]
		if len(vial) > 0:
			for j in range(n):
				other_vial = state.vials[j]
				if i != j and len(other_vial) < depth and (len(other_vial) == 0 or vial[-1] == other_vial[-1]):
					new_state = State([list(vial) for vial in state.vials],state,(i,j))
					
					while (len(new_state.vials[i]) > 0 and len(new_state.vials[j]) < depth and (len(new_state.vials[j]) == 0 or new_state.vials[i][-1] == new_state.vials[j][-1])):
						new_state.vials[j].append(new_state.vials[i].pop()) #pour until the source is empty, the destination is full, or the colors no longer match
					
					key = new_state.normalized()
					if key == solution:
						return new_state
					elif (key not in visited):
						visited.add(key)
						queue.append(new_state)
	return None

if state.normalized() != solution:
	queue.append(state)
	visited.add(state.normalized())
	state = None
	
	while (len(queue) > 0 and state == None):
		state = generate_states(queue.pop(0))

if state == None:
	print("no solution")
	exit()

queue = []
while state.parent != None:
	queue.append(state.move)
	state = state.parent
queue.reverse()

print("\nPress enter to see the next move...")
for move in queue:
	input()
	print(str(move[0]+1) + " --> " + str(move[1]+1))
print("\nEnd")
