import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import random 
import time

# page title
st.title("🌐 Graph Algorithms Visualizer")

# create graph automatically
G = nx.Graph()

# nodes
nodes = ["A", "B", "C", "D", "E", "F"]

# adding nodes
G.add_nodes_from(nodes)

# adding weighted edges automatically
edges = [
    ("A", "B", 4),
    ("A", "C", 2),
    ("B", "D", 5),
    ("C", "D", 8),
    ("C", "E", 10),
    ("D", "E", 2),
    ("D", "F", 6),
    ("E", "F", 3)
]

# inserting edges
for u, v, w in edges:

    G.add_edge(u, v, weight=w)

# graph position
pos = nx.spring_layout(G, seed=42)

# function to draw graph
def draw_graph(highlight_nodes=[],
               highlight_edges=[]):

    plt.figure(figsize=(8, 6))

    # node colors
    node_colors = []

    for node in G.nodes():

        if node in highlight_nodes:

            node_colors.append("green")

        else:

            node_colors.append("skyblue")

    # edge colors
    edge_colors = []

    for edge in G.edges():

        if edge in highlight_edges or (
            edge[1],
            edge[0]
        ) in highlight_edges:

            edge_colors.append("red")

        else:

            edge_colors.append("gray")

    # drawing graph
    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color=node_colors,
        edge_color=edge_colors,
        node_size=2500,
        font_size=15,
        font_weight="bold"
    )

    # edge labels
    labels = nx.get_edge_attributes(
        G,
        "weight"
    )

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=labels
    )

    st.pyplot(plt)

# initial graph
st.subheader("📌 Automatically Generated Graph")

draw_graph()

# bfs algorithm
def bfs(start):

    visited = []

    queue = [start]

    st.subheader("🌐 Breadth First Search")

    while queue:

        node = queue.pop(0)

        if node not in visited:

            visited.append(node)

            st.write(
                f"Visited: {node}"
            )

            draw_graph(
                highlight_nodes=visited
            )

            time.sleep(2)

            for neighbor in G.neighbors(node):

                if neighbor not in visited:

                    queue.append(neighbor)

    st.success(
        f"✅ BFS Traversal: {visited}"
    )

# dfs algorithm
def dfs(start):

    visited = []

    stack = [start]

    st.subheader("🌲 Depth First Search")

    while stack:

        node = stack.pop()

        if node not in visited:

            visited.append(node)

            st.write(
                f"Visited: {node}"
            )

            draw_graph(
                highlight_nodes=visited
            )

            time.sleep(2)

            neighbors = list(
                G.neighbors(node)
            )

            neighbors.reverse()

            for neighbor in neighbors:

                if neighbor not in visited:

                    stack.append(neighbor)

    st.success(
        f"✅ DFS Traversal: {visited}"
    )

# dijkstra algorithm
def dijkstra(start, end):

    st.subheader(
        "🚀 Dijkstra's Shortest Path"
    )

    # shortest path
    path = nx.dijkstra_path(
        G,
        start,
        end,
        weight="weight"
    )

    # shortest distance
    distance = nx.dijkstra_path_length(
        G,
        start,
        end,
        weight="weight"
    )

    # highlighting path gradually
    highlighted = []

    for i in range(len(path) - 1):

        edge = (
            path[i],
            path[i + 1]
        )

        highlighted.append(edge)

        st.write(
            f"Moving from "
            f"{path[i]} ➜ {path[i+1]}"
        )

        draw_graph(
            highlight_nodes=path,
            highlight_edges=highlighted
        )

        time.sleep(2)

    st.success(
        f"✅ Shortest Path: {path}"
    )

    st.success(
        f"📏 Total Distance: {distance}"
    )

# start node
start_node = st.selectbox(
    "Select Start Node",
    nodes
)

# end node
end_node = st.selectbox(
    "Select Destination Node",
    nodes,
    index=5
)

# buttons
col1, col2, col3 = st.columns(3)

# bfs button
with col1:

    if st.button("Run BFS"):

        bfs(start_node)

# dfs button
with col2:

    if st.button("Run DFS"):

        dfs(start_node)

# dijkstra button
with col3:

    if st.button("Run Dijkstra"):

        dijkstra(
            start_node,
            end_node
        )

# complexity section
st.info("""
📊 Algorithm Complexities

Breadth First Search:
O(V + E)

Depth First Search:
O(V + E)

Dijkstra's Algorithm:
O((V + E) log V)

Where:
V = Vertices
E = Edges
""")