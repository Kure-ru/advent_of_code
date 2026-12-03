from itertools import product

SHIFTS = [0]  # use [0] to disable shifting

def parse_input(file_path):
    with open(file_path) as file:
        return [list(line) for line in file.read().strip().split('\n')]

# Collect all '#' positions
def find_trees(grid):
    return {(r, c)
            for r, row in enumerate(grid)
            for c, char in enumerate(row)
            if char == '#'}

def main():
    grid = parse_input('./input.txt')
    len_rows, len_cols = len(grid), len(grid[0])
    trees = find_trees(grid)

    # position -> trees that can be moved onto it
    reach = {}
    for r, c in trees:
        for s in SHIFTS:
            if 0 <= c + s < len_cols:
                reach.setdefault((r, c + s), []).append((r, c))

    points = sorted(reach)
    total = 0

    for i, (r0, c0) in enumerate(points):
        for j in range(i + 1, len(points)):
            r1, c1 = points[j]
            dr, dc = r1 - r0, c1 - c0

            # each square has exactly one side pointing this way
            if dr <= 0 or dc < 0:
                continue

            p2 = (r1 + dc, c1 - dr)
            if p2 not in reach:
                continue
            p3 = (r0 + dc, c0 - dr)
            if p3 not in reach:
                continue

            candidates = (reach[points[i]], reach[points[j]], reach[p2], reach[p3])
            if any(len(set(combo)) == 4 for combo in product(*candidates)):
                total += 1

    print(total)

if __name__ == "__main__":
    main()