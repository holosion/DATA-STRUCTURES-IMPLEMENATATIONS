import streamlit as st
import heapq
import math
import time

# page title
st.title("🌳 Min Heap and Max Heap Visualizer")

# session state
if "min_heap" not in st.session_state:

    st.session_state.min_heap = []

if "max_heap" not in st.session_state:

    st.session_state.max_heap = []

# function to display heap as tree
def draw_heap(heap, title, color):

    st.subheader(title)

    # checking empty heap
    if len(heap) == 0:

        st.warning("Heap is Empty")

        return

    level = 0
    index = 0
    total = len(heap)

    # displaying tree levels
    while index < total:

        # nodes at current level
        nodes = 2 ** level

        cols = st.columns(nodes)

        for i in range(nodes):

            if index >= total:

                break

            with cols[i]:

                st.markdown(
                    f"""
                    <div style="
                        background:{color};
                        color:white;
                        width:60px;
                        height:60px;
                        border-radius:50%;
                        display:flex;
                        justify-content:center;
                        align-items:center;
                        margin:auto;
                        font-size:20px;
                        font-weight:bold;
                    ">
                    {heap[index]}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            index += 1

        st.write("")

        level += 1

# insert into min heap
def insert_min(value):

    st.write(
        f"📥 Inserting {value} into Min Heap"
    )

    time.sleep(1)

    heapq.heappush(
        st.session_state.min_heap,
        value
    )

# insert into max heap
def insert_max(value):

    st.write(
        f"📥 Inserting {value} into Max Heap"
    )

    time.sleep(1)

    # negative values for max heap
    heapq.heappush(
        st.session_state.max_heap,
        -value
    )

# delete min
def delete_min():

    if len(st.session_state.min_heap) == 0:

        st.error("Min Heap is Empty")

        return

    removed = heapq.heappop(
        st.session_state.min_heap
    )

    st.success(
        f"✅ Removed {removed} from Min Heap"
    )

# delete max
def delete_max():

    if len(st.session_state.max_heap) == 0:

        st.error("Max Heap is Empty")

        return

    removed = -heapq.heappop(
        st.session_state.max_heap
    )

    st.success(
        f"✅ Removed {removed} from Max Heap"
    )

# input value
value = st.number_input(
    "Enter Integer Value",
    step=1
)

# buttons
col1, col2, col3, col4 = st.columns(4)

# min heap insert
with col1:

    if st.button("Insert Min Heap"):

        insert_min(int(value))

# max heap insert
with col2:

    if st.button("Insert Max Heap"):

        insert_max(int(value))

# delete min
with col3:

    if st.button("Delete Min"):

        delete_min()

# delete max
with col4:

    if st.button("Delete Max"):

        delete_max()

# converting max heap back
max_heap_display = [
    -x for x in st.session_state.max_heap
]

# displaying heaps
col5, col6 = st.columns(2)

with col5:

    draw_heap(
        st.session_state.min_heap,
        "🌿 Min Heap Tree",
        "#2ecc71"
    )

with col6:

    draw_heap(
        max_heap_display,
        "🔥 Max Heap Tree",
        "#e74c3c"
    )

# heap arrays
st.subheader("📦 Heap Arrays")

st.write(
    f"Min Heap Array: "
    f"{st.session_state.min_heap}"
)

st.write(
    f"Max Heap Array: "
    f"{max_heap_display}"
)

# complexity information
st.info("""
📊 Heap Complexities

Insertion:
O(log n)

Deletion:
O(log n)

Access Root:
O(1)

Searching:
O(n)
""")