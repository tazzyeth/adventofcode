"""points = read X,Y,Z per line
edges = []

for each pair (i < j):
    d2 = (xi-xj)^2 + (yi-yj)^2 + (zi-zj)^2   # use squared distance
    edges.append(d2, i, j)

sort edges by d2 ascending

DSU init with N points

for k in 0..999:
    (d2, i, j) = edges[k]
    DSU.union(i, j)

component_sizes = DSU.get_all_component_sizes()
take top 3 sizes, multiply them
print result"""



import sys
from pathlib import Path


def read_input() -> list[tuple[int, int, int]]:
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

    def component_sizes(self) -> list[int]:
        # compress, then count by root using stored size
        roots = {self.find(i) for i in range(len(self.parent))}
        return [self.size[r] for r in roots]


def solve(points: list[tuple[int, int, int]], m: int = 1000) -> int:
    n = len(points)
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
    for k in range(min(m, len(edges))):
        _, i, j = edges[k]
        dsu.union(i, j)

    sizes = sorted(dsu.component_sizes(), reverse=True)
    return sizes[0] * sizes[1] * sizes[2]


if __name__ == "__main__":
    pts = read_input()
    print(solve(pts, 1000))
