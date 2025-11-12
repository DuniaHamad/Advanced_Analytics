import networkx as nx

G = nx.barabasi_albert_graph(100, 98)

bruecken = list(nx.bridges(G))

print(f"Anzahl der Brücken: {len(bruecken)}")

# Keine Brücken wenn m > 1 bis n-4 groß ist 