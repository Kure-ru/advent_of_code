DIRECTIONS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}
TILES = {'F': {'down', 'right'}, '7': {'down', 'left'}, 'L': {'up', 'right'},
         'J': {'up', 'left'}, '|': {'up', 'down'}, '-': {'left', 'right'}}
OPPOSITE = {'up': 'down', 'down': 'up', 'left': 'right', 'right': 'left'}
PRINT_TIME = {'F': 5, '7': 7, 'L': 11, 'J': 13, '|': 2, '-': 3}


def parse_input(file_path):
    with open(file_path) as file:
        lines = file.read().splitlines()
    return [list(line) for line in lines]


def is_bound(grid, r, c):
    return 0 <= r < len(grid) and 0 <= c < len(grid[0])

def classify(direction, row, col, grid):
    if not is_bound(grid, row, col):
        return 'forbidden'
    piece = grid[row][col]
    if piece == '.':
        return None
    if piece != '#' and OPPOSITE[direction] in TILES[piece]:
        return 'forced'
    return 'forbidden'

def sides_around(row, col, grid):
    forced, forbidden = set(), set()
    for direction, (offset_r, offset_c) in DIRECTIONS.items():
        kind = classify(direction, row + offset_r, col + offset_c, grid)
        if kind == 'forced':
            forced.add(direction)
        elif kind == 'forbidden':
            forbidden.add(direction)
    return forced, forbidden

def candidates(forced, forbidden):
    return [tile for tile, sides in TILES.items() if forced <= sides and not (sides & forbidden)]

def find_neighbors(row, col, grid):
    return candidates(*sides_around(row, col, grid))

def find_dots(grid):
    return [(r, c) for r, row in enumerate(grid) for c, tile in enumerate(row) if tile == '.']

def dot_neighbours(grid, row, col):
    spots = [(row + dr, col + dc) for dr, dc in DIRECTIONS.values()]
    return [(r, c) for r, c in spots if is_bound(grid, r, c) and grid[r][c] == '.']

def count_tiles(grid):
    return sum(tile != '#' for row in grid for tile in row)

def place(grid, row, col, tile, trail):
    grid[row][col] = tile
    trail.append((row, col))

def undo(grid, trail):
    for row, col in trail:
        grid[row][col] = '.'

def propagate(grid, queue, trail):
    while queue:
        row, col = queue.pop()
        if grid[row][col] != '.':
            continue
        options = find_neighbors(row, col, grid)
        if not options:
            return False
        if len(options) == 1:
            place(grid, row, col, options[0], trail)
            queue.extend(dot_neighbours(grid, row, col))
    return True

def loop_length(grid, start):
    row, col = start
    move = next(iter(TILES[grid[row][col]]))
    length = 0
    while True:
        dr, dc = DIRECTIONS[move]
        row, col = row + dr, col + dc
        length += 1
        if (row, col) == start:
            return length
        tile = grid[row][col]
        if tile == '.':
            return None
        move = next(iter(TILES[tile] - {OPPOSITE[move]}))

def closes_early(grid, row, col, total):
    length = loop_length(grid, (row, col))
    return length is not None and length != total

def is_single_loop(grid, total):
    start = next((r, c) for r, row in enumerate(grid) for c, tile in enumerate(row) if tile in TILES)
    return loop_length(grid, start) == total

def survives(grid, row, col, tile, total):
    trail = []
    place(grid, row, col, tile, trail)
    ok = (propagate(grid, dot_neighbours(grid, row, col), trail)
          and not closes_early(grid, row, col, total))
    undo(grid, trail)
    return ok

def narrow(grid, row, col, total):
    forced, _ = sides_around(row, col, grid)
    if not forced:
        return False
    options = find_neighbors(row, col, grid)
    viable = [tile for tile in options if survives(grid, row, col, tile, total)]
    if not viable:
        raise ValueError('contradiction')
    if len(viable) > 1:
        return False
    trail = []
    place(grid, row, col, viable[0], trail)
    if not propagate(grid, dot_neighbours(grid, row, col), trail):
        raise ValueError('contradiction')
    return True


def narrow_all(grid, total):
    progress = True
    while progress:
        progress = False
        for row, col in find_dots(grid):
            if grid[row][col] == '.' and narrow(grid, row, col, total):
                progress = True

def next_dot(grid, start):
    width = len(grid[0])
    for index in range(start, len(grid) * width):
        if grid[index // width][index % width] == '.':
            return index
    return None

def solve(grid, total, start=0):
    index = next_dot(grid, start)
    if index is None:
        return is_single_loop(grid, total)
    row, col = divmod(index, len(grid[0]))
    for tile in find_neighbors(row, col, grid):
        trail = []
        place(grid, row, col, tile, trail)
        if (propagate(grid, dot_neighbours(grid, row, col), trail)
                and not closes_early(grid, row, col, total)
                and solve(grid, total, index + 1)):
            return True
        undo(grid, trail)
    return False

def count_traces(grid):
    ms = 0
    for r_idx, row in enumerate(grid):
        for t_idx, tile in enumerate(row):
            factor = 1 + r_idx + 1000 * t_idx
            ms += PRINT_TIME.get(tile, 0) * factor
    return ms

def print_grid(grid):
    for line in grid:
        print(''.join(line))

def main(file_path='./input.txt'):
    grid = parse_input(file_path)
    total = count_tiles(grid)

    if not propagate(grid, find_dots(grid), []):
        print("contradiction in the input")
        return
    narrow_all(grid, total)
    print("dots left after narrowing:", len(find_dots(grid)))

    if find_dots(grid) and not solve(grid, total):
        print("no solution")
        return
    if len(grid) <= 30:
        print_grid(grid)
    print(count_traces(grid), "microseconds")


if __name__ == "__main__":
    main()