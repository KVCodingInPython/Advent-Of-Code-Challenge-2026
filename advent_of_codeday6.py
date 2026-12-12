from collections import defaultdict, deque
import math

def solve(puzzle_input: str) -> str:
    adj = defaultdict(set)
    for line in puzzle_input.strip().splitlines():
        node, neighbors = line.split("-")
        for neighbor in neighbors.split(","):
            adj[node].add(neighbor)
            adj[neighbor].add(node)

    total_nodes = len(adj)
    n = math.isqrt(total_nodes)
    assert n * n == total_nodes and n % 2 == 1, "Grid must be an odd-sized square"

    # Corners are the 4 nodes with degree 2
    corners = [node for node, neighbors in adj.items() if len(neighbors) == 2]

    def bfs_distances(start: str) -> dict[str, int]:
        dists = {start: 0}
        queue = deque([start])
        while queue:
            curr = queue.popleft()
            for nxt in adj[curr]:
                if nxt not in dists:
                    dists[nxt] = dists[curr] + 1
                    queue.append(nxt)
        return dists

    corner_dists = [bfs_distances(c) for c in corners]
    target_dist = n - 1

    # The center light is at distance (N - 1) from all 4 corners
    for node in adj:
        if all(d[node] == target_dist for d in corner_dists):
            return node


def solve_part2(puzzle_input: str) -> str:
    # 1. Build undirected adjacency graph
    adj = defaultdict(set)
    for line in puzzle_input.strip().splitlines():
        node, neighbors = line.split("-")
        for neighbor in neighbors.split(","):
            adj[node].add(neighbor)
            adj[neighbor].add(node)

    n = math.isqrt(len(adj))
    assert n * n == len(adj), "Input does not form a square grid"

    # 2. Reconstruct the grid in a canonical (0..n-1, 0..n-1) orientation
    corners = [node for node, nbrs in adj.items() if len(nbrs) == 2]
    start_corner = corners[0]
    c_nbrs = list(adj[start_corner])

    grid = {(0, 0): start_corner, (0, 1): c_nbrs[0], (1, 0): c_nbrs[1]}
    visited = {start_corner, c_nbrs[0], c_nbrs[1]}

    for r in range(n):
        for c in range(n):
            curr = grid[(r, c)]
            # 1. Fill right neighbor (r, c + 1) if not yet placed
            if c + 1 < n and (r, c + 1) not in grid:
                unvisited = [nbr for nbr in adj[curr] if nbr not in visited]
                if r == 0:
                    nxt = [nbr for nbr in unvisited if len(adj[nbr]) <= 3][0]
                else:
                    above_right = grid[(r - 1, c + 1)]
                    nxt = [nbr for nbr in unvisited if above_right in adj[nbr]][0]
                grid[(r, c + 1)] = nxt
                visited.add(nxt)

            # 2. Fill bottom neighbor (r + 1, c) if not yet placed
            if r + 1 < n and (r + 1, c) not in grid:
                unvisited = [nbr for nbr in adj[curr] if nbr not in visited]
                nxt = unvisited[0]
                grid[(r + 1, c)] = nxt
                visited.add(nxt)


    # Reverse lookup: light_id -> (r, c)
    pos = {node: coord for coord, node in grid.items()}

    # 3. Test all 8 rotations/flips + translation to match lights 1, 2, and 3
    transforms = [
        lambda r, c: (r, c),
        lambda r, c: (-r, c),
        lambda r, c: (r, -c),
        lambda r, c: (-r, -c),
        lambda r, c: (c, r),
        lambda r, c: (-c, r),
        lambda r, c: (c, -r),
        lambda r, c: (-c, -r),
    ]

    targets = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }

    for tf in transforms:
        r1, c1 = tf(*pos["1"])
        dx = targets["1"][0] - r1
        dy = targets["1"][1] - c1

        if all(
            (tf(*pos[k])[0] + dx, tf(*pos[k])[1] + dy) == target
            for k, target in targets.items()
        ):
            r_ans, c_ans = tf(*pos["2026"])
            return f"{r_ans + dx},{c_ans + dy}"

    raise ValueError("No valid orientation found!")


with open("advent_of_codeday6.txt") as f:
    print(solve_part2(f.read()))


with open("advent_of_codeday6.txt") as f:
    print(solve(f.read()))

