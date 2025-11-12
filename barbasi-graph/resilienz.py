import networkx as nx
import matplotlib.pyplot as plt
import random


n = 1000
m = 4
G = nx.barabasi_albert_graph(n, m)



def messen(G):
    if len(G) == 0:
        return 0, 0
    # Größte Komponente 
    größte_komponente = max(nx.connected_components(G), key=len)
    teilgraph = G.subgraph(größte_komponente)
    # Größe (Anteil)
    größe = len(teilgraph) / n
    # Clustering-Koeffizient
    clustering = nx.average_clustering(G)
    return größe, clustering


# sukzessiven Löschen
def löschen(G, strategie):
    G = G.copy()
    knoten = list(G.nodes())

    if strategie == "zufällig":
        random.shuffle(knoten)
    elif strategie == "aufsteigend":
        knoten = sorted(knoten, key=lambda x: G.degree(x))
    elif strategie == "absteigend":
        knoten = sorted(knoten, key=lambda x: G.degree(x), reverse=True)

    anteile = []
    größen = []
    cluster = []

    schritt = 50
    for i in range(0, len(knoten), schritt):
        zu_löschen = knoten[i:i+schritt]
        G.remove_nodes_from(zu_löschen)

        größe, clust = messen(G)
        anteile.append(i / n)
        größen.append(größe)
        cluster.append(clust)

        if len(G) == 0:
            break

    return anteile, größen, cluster

strategien = ["zufällig", "aufsteigend", "absteigend"]
ergebnisse = {}

for s in strategien:
    print(f"Starte: {s}")
    ergebnisse[s] = löschen(G, s)

# 5️⃣ Ergebnisse plotten
plt.figure(figsize=(12, 5))

# Größe der größten Komponente
plt.subplot(1, 2, 1)
for s in strategien:
    plt.plot(ergebnisse[s][0], ergebnisse[s][1], label=s)
plt.xlabel("Anteil gelöschter Knoten")
plt.ylabel("Größe größter Komponente")
plt.title("Zusammenhang des Netzwerks")
plt.legend()

# Clustering-Koeffizient
plt.subplot(1, 2, 2)
for s in strategien:
    plt.plot(ergebnisse[s][0], ergebnisse[s][2], label=s)
plt.xlabel("Anteil gelöschter Knoten")
plt.ylabel("Clustering-Koeffizient")
plt.title("Veränderung des Clustering-Koeffizienten")
plt.legend()

plt.tight_layout()
plt.show()
