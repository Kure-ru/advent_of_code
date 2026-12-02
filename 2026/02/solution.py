waypoints = "roygbv"

instructions_dict = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}

with open("./input.txt") as file:
    for line in file:
        for char in line.strip():
            instructions_dict[char] += 1

def find_index(c):
    return waypoints.index(c)

def find_best(candidates, position):
    return max(candidates, key=lambda c: count_steps(position, find_index(c)))

def count_steps(from_idx, to_idx):
    return (to_idx - from_idx - 1) % 6 + 1

position = 0
total_steps = 0
program = []

# := (walrus) assigns and returns the value in one expression.
# Here it builds `candidates` and tests it: an empty list is falsy,
# so the loop ends once no colour has a count above 0
while candidates := [c for c, count in instructions_dict.items() if count > 0]:
    best = find_best(candidates, position)

    total_steps += count_steps(position, find_index(best))

    instructions_dict[best] -= 1

    program.append(best)
    position = find_index(best)


print(total_steps)