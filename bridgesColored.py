import networkx as nx
from matplotlib import pyplot as plt

def bfs_traversal(g, start):
    visited = set()
    queue = [start]
    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.add(node)
            for neighbor in g.neighbors(node):
                if neighbor not in visited:
                    queue.append(neighbor)
    return visited

def get_connected_components(g):
    all_nodes = set(g.nodes())
    components = []
    while all_nodes:
        start = next(iter(all_nodes))
        visited = bfs_traversal(g, start)
        components.append(list(visited))
        all_nodes -= visited
    return components

def is_bridge(g, u, v):
    if not g.has_edge(u, v):
        return False
    
    num_components_before = len(get_connected_components(g))
    g.remove_edge(u, v)
    num_components_after = len(get_connected_components(g))
    g.add_edge(u, v)
    
    return num_components_after > num_components_before

def find_bridges(g):
    bridges = []
    for u, v in g.edges():
        if is_bridge(g, u, v):
            bridges.append((u, v))
    return bridges

# Beispielgraph
g = nx.Graph()
g.add_edges_from([(1,2),(1,3),(4,5),(5,6),(7,8),(8,9),(7,9),(5,8),(2,6)])

# Brücken finden
bridges = find_bridges(g)
print("Brücken sind:", bridges)

# Verbundene Komponenten anzeigen
components = get_connected_components(g)
for i, comp in enumerate(components, start=1):
    print(f"Komponente {i}:", comp)

# Graph visualisieren
pos = nx.spring_layout(g)  # Layout für Knoten

# Farben für Kanten festlegen
edge_colors = ['red' if (u, v) in bridges or (v, u) in bridges else 'black' for u, v in g.edges()]

# Zeichnen (Standard-Knotenfarbe und -größe)
nx.draw(g, pos, with_labels=True, edge_color=edge_colors, width=2)
plt.show()
