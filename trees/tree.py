# importing streamlit for web interface
import streamlit as st

# importing graphviz for drawing tree
from graphviz import Digraph

# importing time module
import time

# importing sys for memory usage
import sys

# ---------------- TREE NODE CLASS ----------------

# creating node class
class Node:

    # constructor function
    def __init__(self, value):

        # storing node value
        self.value = value

        # left child pointer
        self.left = None

        # right child pointer
        self.right = None

# ---------------- INSERT FUNCTION ----------------

# function to insert node
def insert(root, value):

    # checking if tree empty
    if root is None:

        # creating new node
        return Node(value)

    # checking smaller value
    if value < root.value:

        # inserting into left subtree
        root.left = insert(
            root.left,
            value
        )

    # checking larger value
    elif value > root.value:

        # inserting into right subtree
        root.right = insert(
            root.right,
            value
        )

    # returning root node
    return root

# ---------------- FIND MINIMUM ----------------

# function to find minimum node
def find_min(node):

    # traversing left side
    while node.left:

        # moving left
        node = node.left

    # returning smallest node
    return node

# ---------------- DELETE FUNCTION ----------------

# function to delete node
def delete(root, value):

    # checking empty tree
    if root is None:

        return root

    # checking smaller value
    if value < root.value:

        # deleting from left subtree
        root.left = delete(
            root.left,
            value
        )

    # checking larger value
    elif value > root.value:

        # deleting from right subtree
        root.right = delete(
            root.right,
            value
        )

    else:

        # node found

        # checking no left child
        if root.left is None:

            return root.right

        # checking no right child
        elif root.right is None:

            return root.left

        # finding inorder successor
        temp = find_min(root.right)

        # replacing value
        root.value = temp.value

        # deleting duplicate node
        root.right = delete(
            root.right,
            temp.value
        )

    # returning root
    return root

# ---------------- INORDER TRAVERSAL ----------------

# inorder traversal function
def inorder(root):

    # checking tree exists
    if root:

        # left -> root -> right
        return inorder(root.left) + \
               [root.value] + \
               inorder(root.right)

    # empty list if no node
    return []

# ---------------- PREORDER TRAVERSAL ----------------

# preorder traversal function
def preorder(root):

    # checking tree exists
    if root:

        # root -> left -> right
        return [root.value] + \
               preorder(root.left) + \
               preorder(root.right)

    # empty list
    return []

# ---------------- POSTORDER TRAVERSAL ----------------

# postorder traversal function
def postorder(root):

    # checking tree exists
    if root:

        # left -> right -> root
        return postorder(root.left) + \
               postorder(root.right) + \
               [root.value]

    # empty list
    return []

# ---------------- MEMORY FUNCTION ----------------

# function to calculate memory
def get_size(obj):

    # getting object size
    size = sys.getsizeof(obj)

    # checking dictionary
    if isinstance(obj, dict):

        # adding dictionary values
        size += sum(
            get_size(v)
            for v in obj.values()
        )

        # adding dictionary keys
        size += sum(
            get_size(k)
            for k in obj.keys()
        )

    # checking custom objects
    elif hasattr(obj, '__dict__'):

        # adding object attributes
        size += get_size(obj.__dict__)

    # checking list tuple set
    elif isinstance(
        obj,
        (list, tuple, set)
    ):

        # adding elements
        size += sum(
            get_size(i)
            for i in obj
        )

    # returning total size
    return size

# ---------------- DRAW TREE FUNCTION ----------------

# function to draw tree
def draw_tree(root):

    # creating graph object
    dot = Digraph()

    # recursive function
    def add_nodes(node):

        # checking node exists
        if node:

            # adding node
            dot.node(
                str(node.value)
            )

            # checking left child
            if node.left:

                # creating edge
                dot.edge(
                    str(node.value),
                    str(node.left.value)
                )

                # recursive left call
                add_nodes(node.left)

            # checking right child
            if node.right:

                # creating edge
                dot.edge(
                    str(node.value),
                    str(node.right.value)
                )

                # recursive right call
                add_nodes(node.right)

    # starting recursion
    add_nodes(root)

    # returning graph
    return dot

# ---------------- STREAMLIT PAGE ----------------

# setting page configuration
st.set_page_config(

    page_title="Tree Visualizer",

    layout="centered"

)

# application title
st.title(
    "🌳 Binary Search Tree Visualizer"
)

# ---------------- SESSION STATE ----------------

# checking if tree exists
if "root" not in st.session_state:

    # creating empty tree
    st.session_state.root = None

# ---------------- USER INPUT ----------------

# number input
value = st.number_input(

    "Enter Value",

    step=1

)

# creating columns
col1, col2, col3 = st.columns(3)

# ---------------- INSERT BUTTON ----------------

# insert button
if col1.button("Insert"):

    # starting timer
    start_time = time.perf_counter()

    # inserting value
    st.session_state.root = insert(

        st.session_state.root,

        value

    )

    # ending timer
    end_time = time.perf_counter()

    # calculating execution time
    elapsed_time = end_time - start_time

    # calculating memory
    memory_used = get_size(
        st.session_state.root
    )

    # success message
    st.success(
        f"Inserted {value}"
    )

    # displaying time
    st.write(
        f"⏱ Time: "
        f"{elapsed_time:.8f} seconds"
    )

    # displaying memory
    st.write(
        f"🧠 Memory: "
        f"{memory_used} bytes"
    )

    # complexities
    st.write(
        "📊 Time Complexity: O(h)"
    )

    st.write(
        "📊 Space Complexity: O(h)"
    )

# ---------------- DELETE BUTTON ----------------

# delete button
if col2.button("Delete"):

    # starting timer
    start_time = time.perf_counter()

    # deleting node
    st.session_state.root = delete(

        st.session_state.root,

        value

    )

    # ending timer
    end_time = time.perf_counter()

    # calculating time
    elapsed_time = end_time - start_time

    # calculating memory
    memory_used = get_size(
        st.session_state.root
    )

    # success message
    st.success(
        f"Deleted {value}"
    )

    # showing time
    st.write(
        f"⏱ Time: "
        f"{elapsed_time:.8f} seconds"
    )

    # showing memory
    st.write(
        f"🧠 Memory: "
        f"{memory_used} bytes"
    )

    # complexities
    st.write(
        "📊 Time Complexity: O(h)"
    )

    st.write(
        "📊 Space Complexity: O(h)"
    )

# ---------------- RESET BUTTON ----------------

# reset button
if col3.button("Reset Tree"):

    # starting timer
    start_time = time.perf_counter()

    # clearing tree
    st.session_state.root = None

    # ending timer
    end_time = time.perf_counter()

    # calculating time
    elapsed_time = end_time - start_time

    # success message
    st.success("Tree Reset")

    # showing time
    st.write(
        f"⏱ Time: "
        f"{elapsed_time:.8f} seconds"
    )

    # showing memory
    st.write("🧠 Memory: 0 bytes")

    # complexities
    st.write(
        "📊 Time Complexity: O(1)"
    )

    st.write(
        "📊 Space Complexity: O(1)"
    )

# divider line
st.divider()

# ---------------- DISPLAY TREE ----------------

# checking if tree exists
if st.session_state.root:

    # heading
    st.subheader("🌳 Tree Structure")

    # drawing tree
    st.graphviz_chart(

        draw_tree(
            st.session_state.root
        )

    )

    # traversal heading
    st.subheader("🔁 Traversals")

    # starting traversal timer
    start_time = time.perf_counter()

    # inorder traversal
    in_order = inorder(
        st.session_state.root
    )

    # preorder traversal
    pre_order = preorder(
        st.session_state.root
    )

    # postorder traversal
    post_order = postorder(
        st.session_state.root
    )

    # ending traversal timer
    end_time = time.perf_counter()

    # calculating memory
    memory_used = get_size(
        st.session_state.root
    )

    # displaying inorder
    st.write(
        "Inorder:",
        in_order
    )

    # displaying preorder
    st.write(
        "Preorder:",
        pre_order
    )

    # displaying postorder
    st.write(
        "Postorder:",
        post_order
    )

    # traversal time
    st.write(
        f"⏱ Traversal Time: "
        f"{(end_time - start_time):.8f} seconds"
    )

    # memory usage
    st.write(
        f"🧠 Memory: "
        f"{memory_used} bytes"
    )

    # complexities
    st.write(
        "📊 Time Complexity: O(n)"
    )

    st.write(
        "📊 Space Complexity: O(h)"
    )

# empty tree message
else:

    st.info(
        "Tree is empty. "
        "Insert values to begin."
    )