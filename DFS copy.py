import networkx as nx

# Diese Funktion sucht alle Brücken in einem Graphen mit einer Tiefensuche (DFS)
def find_bridges(graph):
    time = 0  # Zähler, um festzuhalten, wann jeder Knoten besucht wurde
    visited = {}  # Merkt sich, ob ein Knoten schon besucht wurde
    discovery_time = {}  # Wann ein Knoten zum ersten Mal besucht wurde
    low_time = {}  # Der niedrigste erreichbare Entdeckungszeitpunkt
    parent = {}  # Speichert, von welchem Knoten man gekommen ist
    bridges = []  # Hier speichern wir alle gefundenen Brücken

    # Hilfsfunktion für die rekursive Tiefensuche
    def dfs(u):
        nonlocal time  # Wir wollen auf die äußere Variable "time" zugreifen
        visited[u] = True
        time += 1
        discovery_time[u] = time
        low_time[u] = time

        # Alle Nachbarn des Knotens durchgehen
        for v in graph.neighbors(u):
            if v not in visited:
                parent[v] = u
                dfs(v)

                # Den niedrigsten erreichbaren Wert aktualisieren
                low_time[u] = min(low_time[u], low_time[v])

                # Wenn der Nachbar keine Rückkante hat, ist (u,v) eine Brücke
                if low_time[v] > discovery_time[u]:
                    bridges.append((u, v))
            elif parent.get(u) != v:
                # Rückkante gefunden – niedrigsten Wert aktualisieren
                low_time[u] = min(low_time[u], discovery_time[v])

    # Alle Knoten durchgehen (für den Fall, dass der Graph nicht zusammenhängend ist)
    for node in graph.nodes():
        if node not in visited:
            parent[node] = None
            dfs(node)

    return bridges


# Beispielgraph erstellen
g = nx.Graph()
g.add_edges_from([(1,2), (1,3), (4,5), (5,6), (7,8), (8,9), (7,9), (5,8), (2,6)])

# Brücken finden
bruecken = find_bridges(g)
print("Gefundene Brücken:", bruecken)
