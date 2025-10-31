# DFS muss nicht zwingend rekursiv implementiert werden benutzen

# Das ist die Iterative Variante 
import networkx as nx

def find_bridges_iterative(graph):
    visited = set()
    discovery_time = {}
    low_time = {}
    parent = {}
    bridges = []
    time = 0

    for start in graph.nodes():
        if start in visited:
            continue

        stack = [(start, None, iter(graph.neighbors(start)))]  
        while stack:
            u, par, neighbors = stack[-1]

            if u not in visited:
                visited.add(u)
                time += 1
                discovery_time[u] = low_time[u] = time
                parent[u] = par

            for v in neighbors:
                if v == par:
                    continue
                if v not in visited:
                    stack.append((v, u, iter(graph.neighbors(v))))
                    break
                else:
                    low_time[u] = min(low_time[u], discovery_time[v])
            else:
                stack.pop()
                if par is not None:
                    low_time[par] = min(low_time[par], low_time[u])
                    if low_time[u] > discovery_time[par]:
                        bridges.append((par, u))

    return bridges

g = nx.Graph()
g.add_edges_from([(1,2), (1,3), (4,5), (5,6), (7,8), (8,9), (7,9), (5,8), (2,6)])

bruecken = find_bridges_iterative(g)
print("Das ist die iterative Variante:", bruecken)


# Das ist die rekursive Variante 
def find_bridges_recursive(graph):
    time = 0
    visited = {}
    discovery_time = {}
    low_time = {}
    parent = {}
    bridges = []

    def dfs(u):
        nonlocal time
        visited[u] = True
        time += 1
        discovery_time[u] = time
        low_time[u] = time

        for v in graph.neighbors(u):
            if v not in visited:
                parent[v] = u
                dfs(v)
                low_time[u] = min(low_time[u], low_time[v])
                if low_time[v] > discovery_time[u]:
                    bridges.append((u, v))
            elif v != parent.get(u):
                low_time[u] = min(low_time[u], discovery_time[v])

    for node in graph.nodes():
        if node not in visited:
            parent[node] = None
            dfs(node)

    return bridges

g = nx.Graph()
g.add_edges_from([(1,2), (1,3), (4,5), (5,6), (7,8), (8,9), (7,9), (5,8), (2,6)])

bruecken = find_bridges_recursive(g)
print("Das ist die rekusive Variante:", bruecken)