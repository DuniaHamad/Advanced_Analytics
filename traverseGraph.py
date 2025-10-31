import networkx as nx
from matplotlib import pyplot as plt

def traversal(g,s,traversal_only=False):
    # initialise traversal number
    traversal_number = 0
    visited = []
    open = [s]
    while len(open) > 0:
        s = open.pop(0)
        if traversal_only:
            g.nodes[s]["traversal_number"] = traversal_number
            traversal_number += 1
        visited.append(s)
        next = [n for n in nx.neighbors(g, s)]
        for node in next:
            if node not in visited and node not in open:
                open.append(node)
    return visited

def get_connected_components(g):
    connected_components = []
    all_nodes = list(g.nodes())
    while len(all_nodes) > 0:
        s = all_nodes[0]
        result = traversal(g, s)
        for i in result:
            all_nodes.remove(i)
        connected_components.append(result)
    return connected_components



g=nx.Graph()
g.add_edges_from([(1,2),(1,3),(4,5),(5,6),(5,6),(7,8),(8,9),(7,9)])
g=nx.petersen_graph()
g.add_node(15)

g=nx.fast_gnp_random_graph(100,0.005)
s=get_connected_components(g)
for i in s:
    print(len(i))

nx.draw(g,with_labels=True)
plt.show()
print(g.nodes(data=True))


