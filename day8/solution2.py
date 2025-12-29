"""points = read (x,y,z)
edges = all pairs (i<j) with d2 = squared distance
sort edges by d2

DSU init
components = N

for (d2, i, j) in edges:
    if DSU.union(i, j):        # only if it merges two circuits
        components -= 1
        if components == 1:
            answer = x[i] * x[j]
            print answer
            stop
"""


import sys
from pathlib import Path


def read_points() -> list[tuple[int, int, int]]:
    if not sys.stdin.isatty():
        raw = sys.stdin.read().strip().splitlines()
    else:
        path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("input.txt")
        raw = path.read_text(encoding="utf-8").strip().splitlines()

    pts = []
    for line in raw:
        x, y, z = map(int, line.split(","))
        pts.append((x, y, z))
    return pts


class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, a: int) -> int:
        while self.parent[a] != a:
            self.parent[a] = self.parent[self.parent[a]]
            a = self.parent[a]
        return a

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True


def solve_part2(points: list[tuple[int, int, int]]) -> int:
    n = len(points)
    xs = [p[0] for p in points]

    # build + sort all edges by squared distance
    edges = []
    for i in range(n):
        xi, yi, zi = points[i]
        for j in range(i + 1, n):
            xj, yj, zj = points[j]
            dx = xi - xj
            dy = yi - yj
            dz = zi - zj
            d2 = dx * dx + dy * dy + dz * dz
            edges.append((d2, i, j))

    edges.sort(key=lambda t: t[0])

    dsu = DSU(n)
    components = n

    for _, i, j in edges:
        if dsu.union(i, j):
            components -= 1
            if components == 1:
                return xs[i] * xs[j]

    raise RuntimeError("Never became fully connected (should not happen)")


if __name__ == "__main__":
    pts = read_points()
    print(solve_part2(pts))
