import networkx as nx

def run_pagerank():
    G = nx.DiGraph()
    G.add_edges_from([
        ("doc1", "doc2"),
        ("doc2", "doc3"),
        ("doc3", "doc1"),
        ("doc3", "doc4")
    ])
    return nx.pagerank(G)
