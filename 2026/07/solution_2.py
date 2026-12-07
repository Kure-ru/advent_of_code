import sys
from z3 import Solver, FreshReal, Or, sat, unsat

# Gaussian elimination
# Solves a system of linear equations (several unknowns, several equations)
# by removing one unknown at a time, the way you'd solve "x + y = 20, x - y = 4"
# by adding the two equations to get rid of y.

SOLVER = Solver()
LOCATIONS = {}


def parse_input(file_path):
    with open(file_path) as file:
        return file.read().splitlines()

def get_location(name):
    if name not in LOCATIONS:
        LOCATIONS[name] = (FreshReal(), FreshReal())
    return LOCATIONS[name]

def parse_instruction(instruction):
    splitted = instruction.split(" ")
    x, y = get_location(splitted[0])

    match splitted[2]:
        case "at":
            ax, ay = format_coordinates(splitted[-1])
            SOLVER.add(x == ax, y == ay)
        case "between":
            ax, ay = get_location(splitted[3])
            bx, by = get_location(splitted[5])
            SOLVER.add(x == (ax + bx) / 2, y == (ay + by) / 2)
        case _:
            dx, dy = format_coordinates(splitted[2])
            rx, ry = get_location(splitted[-1])
            SOLVER.add(x == rx + dx, y == ry + dy)

def format_coordinates(text):
    try:
        comma_idx = text.index(",")
        return int(text[:comma_idx]), int(text[comma_idx + 1:])
    except ValueError:
        raise ValueError("No comma")

def is_determined(name, model):
    # if the equations allow another value for this location, it isn't pinned down
    x, y = get_location(name)
    SOLVER.push()
    SOLVER.add(Or(x != model[x], y != model[y]))
    result = SOLVER.check() == unsat
    SOLVER.pop()
    return result

def main():
    file_path, *names = sys.argv[1:]

    for instruction in parse_input(file_path):
        parse_instruction(instruction)

    if SOLVER.check() != sat:
        raise ValueError("The equations contradict each other")

    model = SOLVER.model()
    for name in names:
        x, y = get_location(name)
        print(name, model[x], model[y], "(unique)" if is_determined(name, model) else "(NOT unique)")

if __name__ == "__main__":
    main()