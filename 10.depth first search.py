from collections import defaultdict

class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_edge(self, u, v):
        self.graph[u].append(v)

    def dfs_util(self, v, visited):
        visited[v] = True
        print(v, end=' ')
        for i in self.graph[v]:
            if not visited[i]:
                self.dfs_util(i, visited)

    def dfs(self, start_vertex):
        max_vertex = max(max(self.graph.keys()), max(max(self.graph.values())))
        visited = [False] * (max_vertex + 1)
        self.dfs_util(start_vertex, visited)


num_vertices = int(input("Enter the number of vertices: "))
g = Graph()


num_edges = int(input("Enter the number of edges: "))
for _ in range(num_edges):
    u, v = map(int, input("Enter edge (u v): ").split())
    g.add_edge(u, v)


start_vertex = int(input("Enter the starting vertex for DFS: "))


print("Depth First Search (DFS) starting from vertex", start_vertex, ":")
g.dfs(start_vertex)
