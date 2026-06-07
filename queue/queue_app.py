# queue_app.py
import streamlit as st
from my_queue import Queue

st.set_page_config(page_title="Queue Visualizer", layout="centered")

st.title("📥 Queue Data Structure Visualizer")

# Initialize queue in session state
if "queue" not in st.session_state:
    st.session_state.queue = Queue()

queue = st.session_state.queue

# Input
st.subheader("Enter Value")
value = st.text_input("Value to enqueue")

# Buttons (same clean layout)
col1, col2, col3, col4 = st.columns(4)

# Enqueue
with col1:
    if st.button("Enqueue"):
        if value:
            time_taken = queue.enqueue(value)
            st.success(f"Enqueued {value}")
            st.write("Big O: O(1)")
            st.write(f"Time: {time_taken:.10f} sec")
        else:
            st.warning("Enter a value!")

# Dequeue
with col2:
    if st.button("Dequeue"):
        removed, time_taken = queue.dequeue()
        if removed is None:
            st.warning("Queue is empty!")
        else:
            st.success(f"Dequeued: {removed}")
            st.write("Big O: O(n)")
            st.write(f"Time: {time_taken:.10f} sec")

# Peek
with col3:
    if st.button("Peek"):
        item, time_taken = queue.peek()
        if item is None:
            st.warning("Queue is empty!")
        else:
            st.success(f"Front: {item}")
            st.write("Big O: O(1)")
            st.write(f"Time: {time_taken:.10f} sec")

# Size
with col4:
    if st.button("Size"):
        size, time_taken = queue.size()
        st.success(f"Size: {size}")
        st.write("Big O: O(1)")
        st.write(f"Time: {time_taken:.10f} sec")

# Display queue
st.subheader("Current Queue")

queue_items = queue.display()

if len(queue_items) == 0:
    st.info("Queue is empty")
else:
    st.write("Front → Rear")
    for i, item in enumerate(queue_items):
        st.write(f"{i+1}: {item}")