import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import time

# ---------------- PAGE TITLE ----------------
st.title("🌳 Minimum Spanning Tree Visualizer (Kruskal's Algorithm)")

# ---------------- CREATE GRAPH ----------------
G = nx.Graph()

# nodes
nodes = ["A", "B", "C", "D", "E", "F"]

G.add_nodes_from(nodes)

# weighted edges
edges = [
    ("A", "B", 4),
    ("A", "C", 2),
    ("B", "C", 1),
    ("B", "D", 5),
    ("C", "D", 8),
    ("C", "E", 10),
    ("D", "E", 2),
    ("D", "F", 6),
    ("E", "F", 3)
]

for u, v, w in edges:
    G.add_edge(u, v, weight=w)

pos = nx.spring_layout(G, seed=42)

# ---------------- DRAW FUNCTION ----------------
def draw_graph(mst_edges=[]):

    plt.figure(figsize=(7, 5))

    # node drawing
    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color="skyblue",
        node_size=2000,
        font_size=12,
        font_weight="bold"
    )

    # all edge labels
    labels = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    # highlight MST edges
    nx.draw_networkx_edges(
        G,
        pos,
        edgelist=mst_edges,
        edge_color="red",
        width=3
    )

    st.pyplot(plt)

# ---------------- KRUSKAL ALGORITHM ----------------
def kruskal_mst():

    st.subheader("🌳 Building Minimum Spanning Tree Step by Step")

    # sort edges by weight
    sorted_edges = sorted(edges, key=lambda x: x[2])

    parent = {}
    rank = {}

    # find function
    def find(node):
        if parent[node] != node:
            parent[node] = find(parent[node])
        return parent[node]

    # union function
    def union(a, b):
        rootA = find(a)
        rootB = find(b)

        if rootA != rootB:
            if rank[rootA] > rank[rootB]:
                parent[rootB] = rootA
            elif rank[rootA] < rank[rootB]:
                parent[rootA] = rootB
            else:
                parent[rootB] = rootA
                rank[rootA] += 1

    # initialize disjoint sets
    for node in nodes:
        parent[node] = node
        rank[node] = 0

    mst = []
    total_cost = 0

    # process edges
    for u, v, w in sorted_edges:

        st.write(f"Checking edge {u} - {v} with weight {w}")

        if find(u) != find(v):

            union(u, v)
            mst.append((u, v))
            total_cost += w

            st.success(f"✅ Added edge {u}-{v}")

            draw_graph(mst)

            time.sleep(2)

        else:
            st.error(f"❌ Skipped edge {u}-{v} (cycle detected)")

    st.success(f"🎉 MST Completed!")
    st.write(f"Total Cost = {total_cost}")

# ---------------- BUTTON ----------------
if st.button("Run Kruskal MST"):
    kruskal_mst()

# ---------------- COMPLEXITY ----------------
st.info("""
📊 Kruskal's Algorithm Complexity:

Time Complexity:
O(E log E)

Space Complexity:
O(V + E)

Where:
V = vertices
E = edges
""")

# ---------------- INITIAL GRAPH ----------------
st.subheader("📌 Original Graph")
draw_graph()