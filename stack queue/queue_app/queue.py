# queueapp.py

import streamlit as st
from queue import Queue

# Persist queue in session
if "queue" not in st.session_state:
    st.session_state.queue = Queue()

queue = st.session_state.queue

st.title("Queue Data Structure (Using List)")

# Input
value = st.text_input("Enter value")

# Buttons
col1, col2, col3 = st.columns(3)

# Enqueue
if col1.button("Enqueue"):
    if value:
        queue.enqueue(value)
        st.success(f"Enqueued: {value}")
    else:
        st.warning("Enter a value first")

# Dequeue
if col2.button("Dequeue"):
    result = queue.dequeue()
    st.info(f"Dequeued: {result}")

# Peek
if col3.button("Peek"):
    st.info(f"Front: {queue.peek()}")

# Display queue
st.subheader("Queue Contents")
st.write(queue.display())

# Size
st.write(f"Size: {queue.size()}")