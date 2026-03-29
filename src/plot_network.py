import matplotlib.pyplot as plt
import networkx as nx


def plot_network(node_list, edge_list, edge_labels=False):
    edge_list = [(start, end, 0) for start, end in edge_list]
    # create network
    G = nx.Graph()
    G.add_nodes_from(node_list)
    G.add_weighted_edges_from(edge_list)

    # draw network
    pos = nx.drawing.layout.random_layout(G)
    nx.draw(G, pos)
    node_labels = {node: node for node in list(G.nodes)}

    nx.draw_networkx_labels(G, pos, labels = node_labels)

    if edge_labels:
        labels = nx.get_edge_attributes(G,'weight')
        nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    plt.show()