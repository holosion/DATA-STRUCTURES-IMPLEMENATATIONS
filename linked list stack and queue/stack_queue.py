import streamlit as st
import time
import sys

# ---------------- PAGE TITLE ----------------
st.set_page_config(
    page_title="Linked List Stack and Queue",
    layout="wide"
)

st.title("🔗 Linked List Stack and Queue Visualizer")

# ---------------- NODE CLASS ----------------
class Node:

    def __init__(self, data):

        self.data = data

        self.next = None

# ---------------- STACK CLASS ----------------
class Stack:

    def __init__(self):

        self.top = None

    # push operation
    def push(self, value):

        new_node = Node(value)

        new_node.next = self.top

        self.top = new_node

    # pop operation
    def pop(self):

        if self.top is None:

            return None

        removed = self.top.data

        self.top = self.top.next

        return removed

    # display stack
    def display(self):

        values = []

        current = self.top

        while current:

            values.append(current.data)

            current = current.next

        return values

# ---------------- QUEUE CLASS ----------------
class Queue:

    def __init__(self):

        self.front = None

        self.rear = None

    # enqueue operation
    def enqueue(self, value):

        new_node = Node(value)

        if self.rear is None:

            self.front = new_node

            self.rear = new_node

            return

        self.rear.next = new_node

        self.rear = new_node

    # dequeue operation
    def dequeue(self):

        if self.front is None:

            return None

        removed = self.front.data

        self.front = self.front.next

        if self.front is None:

            self.rear = None

        return removed

    # display queue
    def display(self):

        values = []

        current = self.front

        while current:

            values.append(current.data)

            current = current.next

        return values

# ---------------- SESSION STATE ----------------
if "stack" not in st.session_state:

    st.session_state.stack = Stack()

if "queue" not in st.session_state:

    st.session_state.queue = Queue()

# ---------------- VISUALIZATION ----------------
def draw_stack(values):

    st.subheader("📚 Stack Visualization")

    if len(values) == 0:

        st.warning("Stack is Empty")

        return

    st.write("⬆️ TOP")

    for value in values:

        st.markdown(
            f"""
            <div style="
                width:120px;
                height:50px;
                background:#3498db;
                color:white;
                text-align:center;
                line-height:50px;
                margin:10px auto;
                border-radius:10px;
                font-size:22px;
                font-weight:bold;
            ">
            {value}
            </div>
            """,
            unsafe_allow_html=True
        )

def draw_queue(values):

    st.subheader("🚶 Queue Visualization")

    if len(values) == 0:

        st.warning("Queue is Empty")

        return

    cols = st.columns(len(values))

    for i, value in enumerate(values):

        with cols[i]:

            st.markdown(
                f"""
                <div style="
                    width:80px;
                    height:80px;
                    background:#2ecc71;
                    color:white;
                    text-align:center;
                    line-height:80px;
                    border-radius:50%;
                    font-size:22px;
                    font-weight:bold;
                    margin:auto;
                ">
                {value}
                </div>
                """,
                unsafe_allow_html=True
            )

    st.write("⬅️ FRONT ---------------- REAR ➡️")

# ---------------- USER INPUT ----------------
value = st.number_input(
    "Enter Integer Value",
    step=1
)

# ---------------- STACK OPERATIONS ----------------
st.header("📚 Stack Operations")

col1, col2 = st.columns(2)

# push
with col1:

    if st.button("Push"):

        start = time.time()

        st.session_state.stack.push(
            int(value)
        )

        end = time.time()

        operation_time = end - start

        memory_used = sys.getsizeof(
            st.session_state.stack
        )

        st.success(
            f"✅ {value} Pushed into Stack"
        )

        st.write(
            f"⏱️ Time Taken: "
            f"{operation_time:.10f} seconds"
        )

        st.write(
            f"💾 Memory Used: "
            f"{memory_used} bytes"
        )

        time.sleep(1)

# pop
with col2:

    if st.button("Pop"):

        start = time.time()

        removed = st.session_state.stack.pop()

        end = time.time()

        operation_time = end - start

        memory_used = sys.getsizeof(
            st.session_state.stack
        )

        if removed is None:

            st.error("❌ Stack Underflow")

        else:

            st.success(
                f"🗑️ Removed {removed}"
            )

            st.write(
                f"⏱️ Time Taken: "
                f"{operation_time:.10f} seconds"
            )

            st.write(
                f"💾 Memory Used: "
                f"{memory_used} bytes"
            )

        time.sleep(1)

# display stack
draw_stack(
    st.session_state.stack.display()
)

# ---------------- QUEUE OPERATIONS ----------------
st.header("🚶 Queue Operations")

col3, col4 = st.columns(2)

# enqueue
with col3:

    if st.button("Enqueue"):

        start = time.time()

        st.session_state.queue.enqueue(
            int(value)
        )

        end = time.time()

        operation_time = end - start

        memory_used = sys.getsizeof(
            st.session_state.queue
        )

        st.success(
            f"✅ {value} Added to Queue"
        )

        st.write(
            f"⏱️ Time Taken: "
            f"{operation_time:.10f} seconds"
        )

        st.write(
            f"💾 Memory Used: "
            f"{memory_used} bytes"
        )

        time.sleep(1)

# dequeue
with col4:

    if st.button("Dequeue"):

        start = time.time()

        removed = st.session_state.queue.dequeue()

        end = time.time()

        operation_time = end - start

        memory_used = sys.getsizeof(
            st.session_state.queue
        )

        if removed is None:

            st.error("❌ Queue Underflow")

        else:

            st.success(
                f"🗑️ Removed {removed}"
            )

            st.write(
                f"⏱️ Time Taken: "
                f"{operation_time:.10f} seconds"
            )

            st.write(
                f"💾 Memory Used: "
                f"{memory_used} bytes"
            )

        time.sleep(1)

# display queue
draw_queue(
    st.session_state.queue.display()
)

# ---------------- COMPLEXITIES ----------------
st.info("""
📘 Linked List Stack and Queue Complexities

STACK:
Push → O(1)
Pop → O(1)

QUEUE:
Enqueue → O(1)
Dequeue → O(1)

Space Complexity:
O(n)
""")