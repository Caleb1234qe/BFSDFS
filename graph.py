from collections import deque


class Graph:
    def __init__(self):
        self.adj = {}

    def add_vertex(self, v):
        if v not in self.adj:
            self.adj[v] = []

    def add_edge(self, u, v):
        self.add_vertex(u)
        self.add_vertex(v)
        if v not in self.adj[u]:
            self.adj[u].append(v)
        if u not in self.adj[v]:
            self.adj[v].append(u)

    def dfs(self, start):
        visited = set()
        order = []

        def dfs1(v):
            visited.add(v)
            order.append(v)
            for neighbor in self.adj.get(v, []):
                if neighbor not in visited:
                    dfs1(neighbor)

        dfs1(start)
        return order

    def bfs(self, start):
        visited = set()
        order = []
        queue = deque()

        queue.append(start)
        visited.add(start)

        while queue:
            current = queue.popleft()
            order.append(current)
            for neighbor in self.adj.get(current, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return order
