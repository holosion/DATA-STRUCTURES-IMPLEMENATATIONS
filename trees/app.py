import streamlit as st
from graphviz import Digraph
import time
import sys

# ---------------- TREE LOGIC ----------------
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    elif value > root.value:
        root.right = insert(root.right, value)
    return root

def find_min(node):
    while node.left:
        node = node.left
    return node

def delete(root, value):
    if root is None:
        return root
    
    if value < root.value:
        root.left = delete(root.left, value)
    elif value > root.value:
        root.right = delete(root.right, value)
    else:
        # Node found
        if root.left is None:
            return root.right
        elif root.right is None:
            return root.left
        
        temp = find_min(root.right)
        root.value = temp.value
        root.right = delete(root.right, temp.value)
    
    return root

# Traversals
def inorder(root):
    return inorder(root.left) + [root.value] + inorder(root.right) if root else []

def preorder(root):
    return [root.value] + preorder(root.left) + preorder(root.right) if root else []

def postorder(root):
    return postorder(root.left) + postorder(root.right) + [root.value] if root else []

# ---------------- MEMORY FUNCTION ----------------
def get_size(obj):
    """Recursively estimate memory usage in bytes"""
    size = sys.getsizeof(obj)
    if isinstance(obj, dict):
        size += sum(get_size(v) for v in obj.values())
        size += sum(get_size(k) for k in obj.keys())
    elif hasattr(obj, '__dict__'):
        size += get_size(obj.__dict__)
    elif isinstance(obj, (list, tuple, set)):
        size += sum(get_size(i) for i in obj)
    return size

# ---------------- VISUALIZATION ----------------
def draw_tree(root):
    dot = Digraph()
    
    def add_nodes(node):
        if node:
            dot.node(str(node.value))
            if node.left:
                dot.edge(str(node.value), str(node.left.value))
                add_nodes(node.left)
            if node.right:
                dot.edge(str(node.value), str(node.right.value))
                add_nodes(node.right)
    
    add_nodes(root)
    return dot

# ---------------- STREAMLIT UI ----------------
st.set_page_config(page_title="Tree Visualizer", layout="centered")

st.title("🌳 Binary Search Tree Visualizer (With Performance Metrics)")

# Session state
if "root" not in st.session_state:
    st.session_state.root = None

# Input
value = st.number_input("Enter a value", step=1)

col1, col2, col3 = st.columns(3)

# ---------------- INSERT ----------------
if col1.button("Insert"):
    start_time = time.perf_counter()
    
    st.session_state.root = insert(st.session_state.root, value)
    
    end_time = time.perf_counter()
    
    elapsed_time = end_time - start_time
    memory_used = get_size(st.session_state.root)

    st.success(f"Inserted {value}")
    st.write(f"⏱ Time: {elapsed_time:.8f} seconds")
    st.write(f"🧠 Memory: {memory_used} bytes")
    st.write("📊 Time Complexity: O(h) | Space Complexity: O(h)")

# ---------------- DELETE ----------------
if col2.button("Delete"):
    start_time = time.perf_counter()
    
    st.session_state.root = delete(st.session_state.root, value)
    
    end_time = time.perf_counter()
    
    elapsed_time = end_time - start_time
    memory_used = get_size(st.session_state.root)

    st.success(f"Deleted {value}")
    st.write(f"⏱ Time: {elapsed_time:.8f} seconds")
    st.write(f"🧠 Memory: {memory_used} bytes")
    st.write("📊 Time Complexity: O(h) | Space Complexity: O(h)")

# ---------------- RESET ----------------
if col3.button("Reset Tree"):
    start_time = time.perf_counter()
    
    st.session_state.root = None
    
    end_time = time.perf_counter()
    
    elapsed_time = end_time - start_time

    st.success("Tree Reset")
    st.write(f"⏱ Time: {elapsed_time:.8f} seconds")
    st.write("🧠 Memory: 0 bytes")
    st.write("📊 Time Complexity: O(1) | Space Complexity: O(1)")

st.divider()

# ---------------- DISPLAY TREE ----------------
if st.session_state.root:
    st.subheader("🌳 Tree Structure")
    st.graphviz_chart(draw_tree(st.session_state.root))
    
    st.subheader("🔁 Traversals")
    
    start_time = time.perf_counter()
    
    in_order = inorder(st.session_state.root)
    pre_order = preorder(st.session_state.root)
    post_order = postorder(st.session_state.root)
    
    end_time = time.perf_counter()
    
    memory_used = get_size(st.session_state.root)

    st.write("Inorder:", in_order)
    st.write("Preorder:", pre_order)
    st.write("Postorder:", post_order)

    st.write(f"⏱ Traversal Time: {(end_time - start_time):.8f} seconds")
    st.write(f"🧠 Memory: {memory_used} bytes")
    st.write("📊 Time Complexity: O(n) | Space Complexity: O(h)")
else:
    st.info("Tree is empty. Insert values to begin.")