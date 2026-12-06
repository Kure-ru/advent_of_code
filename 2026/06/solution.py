import collections
import networkx as nx

TRANSFORMS = [
    lambda x, y: (x, y),
    lambda x, y: (-x, y),
    lambda x, y: (x, -y),
    lambda x, y: (-x, -y),
    lambda x, y: (y, x),
    lambda x, y: (-y, x),
    lambda x, y: (y, -x),
    lambda x, y: (-y, -x),
]

def find_layout(edges, grid):
    G = nx.Graph(edges)
    w, h = find_grid_size(grid)
    gm = nx.isomorphism.GraphMatcher(G, nx.grid_2d_graph(w, h))

    if gm.is_isomorphic():
        return gm.mapping

    raise ValueError("grid is not a rectangle")

def find_corner(grid):
    for node in grid:
        if len(grid[node]) == 2:
            return node

def find_grid_size(grid):
    corner = find_corner(grid)
    dists = bfs(grid, corner)
    max_dist = max(dists.values())

    n = len(grid)
    for w in range(1, n + 1):
        if n % w == 0:
            h = n // w
            if w + h - 2 == max_dist:
                return w, h
    raise ValueError("grid is not a rectangle")

def build_graph(connections):
    grid = collections.defaultdict(list)
    for a, b in connections:
        grid[a].append(b)
        grid[b].append(a)
    return grid

def orient(mapping, targets):
    """Return a function node -> (x, y) that puts the targets in place."""
    first = next(iter(targets))
    tx, ty = targets[first]
    for t in TRANSFORMS:
        x, y = t(*mapping[first])
        dx, dy = tx - x, ty - y

        def place(node, t=t, dx=dx, dy=dy):
            px, py = t(*mapping[node])
            return (px + dx, py + dy)

        if all(place(n) == pos for n, pos in targets.items()):
            return place
    raise ValueError("no orientation matches the targets")

def parse_input(file_path):
    connections = []
    with open(file_path) as file:
        for line in file:
            cmd = line.strip()
            dash = cmd.index("-")
            light_id = int(cmd[:dash])
            light_ids = cmd[dash + 1:].split(",")

            for light in light_ids:
                connections.append((light_id, int(light)))
    print(connections)
    return connections

def find_center(grid):
    eccentricities: dict[int, int] = {}
    for node in grid:
        distances = bfs(grid, node)
        # The max distance in each dict is that node's eccentricity
        ecc = max(distances.values())
        eccentricities[node] = ecc

    return min(eccentricities, key=lambda node: eccentricities[node])

def bfs(grid, start):
    """You always reach a node by the shortest path the first time you see it."""
    q = collections.deque([start])
    distances = {start: 0}
    while q:
        node = q.popleft()
        for neighbor in grid[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                q.append(neighbor)
    return distances

def main():
    connections = parse_input('./input.txt')

    graph = build_graph(connections)
    part_1 = find_center(graph)

    mapping = find_layout(connections, graph)
    place = orient(mapping, {1: (47, 30), 2: (29, 59), 3: (56, 35)})
    print(place(2026))

if __name__ == "__main__":
    main()

