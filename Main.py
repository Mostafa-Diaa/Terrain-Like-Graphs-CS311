
from collections import deque


class TerrainLikeGraph:
    def __init__(self, number_of_vertices):
        self.n = number_of_vertices
        self.graph = {i: set() for i in range(number_of_vertices)}

    def add_edge(self, u, v):
        if u == v:
            return

        self.graph[u].add(v)
        self.graph[v].add(u)

    def has_edge(self, u, v):
        return v in self.graph[u]

    def check_x_property(self):
        """
        Check the X-property:
        For a < b < c < d,
        if (a,c) and (b,d) are edges,
        then (a,d) must also be an edge.
        """
        for a in range(self.n):
            for b in range(a + 1, self.n):
                for c in range(b + 1, self.n):
                    for d in range(c + 1, self.n):

                        if self.has_edge(a, c) and self.has_edge(b, d):
                            if not self.has_edge(a, d):
                                return False

        return True

    def shortest_path_bfs(self, start, target):
        """
        Reference shortest-path implementation using BFS.
        Returns the shortest path and its number of edges.
        """
        if start not in self.graph or target not in self.graph:
            raise ValueError("Invalid vertex")

        queue = deque([start])
        parent = {start: None}

        while queue:
            current = queue.popleft()

            if current == target:
                break

            for neighbor in sorted(self.graph[current]):
                if neighbor not in parent:
                    parent[neighbor] = current
                    queue.append(neighbor)

        if target not in parent:
            return None, float("inf")

        path = []
        current = target

        while current is not None:
            path.append(current)
            current = parent[current]

        path.reverse()

        return path, len(path) - 1


def main():
    # Create a graph with 6 vertices
    G = TerrainLikeGraph(6)

    # Add edges
    edges = [
    (0, 1),
    (1, 2),
    (2, 3),
    (3, 4),
    (4, 5),
    (0, 3)
    ]

    for u, v in edges:
        G.add_edge(u, v)

    print("Terrain-like Graph Project")
    print("-------------------------")

    print("X-property:", G.check_x_property())

    start = 0
    target = 5

    path, distance = G.shortest_path_bfs(start, target)

    print("Start:", start)
    print("Target:", target)
    print("Shortest path:", path)
    print("Shortest distance:", distance)


if __name__ == "__main__":
    main()
