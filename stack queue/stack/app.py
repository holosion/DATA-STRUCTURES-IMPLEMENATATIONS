import streamlit as st
from stack import Stack
from queue import Queue


def get_stack():
    if "stack" not in st.session_state:
        st.session_state["stack"] = Stack()
    return st.session_state["stack"]


def get_queue():
    if "queue" not in st.session_state:
        st.session_state["queue"] = Queue()
    return st.session_state["queue"]


st.set_page_config(page_title="Stack & Queue Demo", layout="centered")
st.title("Stack & Queue Demo")

mode = st.sidebar.selectbox("Data structure", ["Stack", "Queue"]) 

if mode == "Stack":
    s = get_stack()
    st.header("Stack (LIFO)")
    with st.form("stack_form"):
        value = st.text_input("Value to push", key="stack_input")
        pushed = st.form_submit_button("Push")
        if pushed:
            s.push(value)
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("Pop"):
            try:
                val = s.pop()
                st.success(f"Popped: {val}")
            except IndexError:
                st.error("Stack is empty")
    with col2:
        if st.button("Peek"):
            st.info(f"Top: {s.peek()}")
    with col3:
        if st.button("Clear Stack"):
            st.session_state["stack"] = Stack()
            st.experimental_rerun()
    st.write("Size:", s.size())
    st.write("Contents (bottom → top):", s.to_list())

else:
    q = get_queue()
    st.header("Queue (FIFO)")
    with st.form("queue_form"):
        value = st.text_input("Value to enqueue", key="queue_input")
        enqueued = st.form_submit_button("Enqueue")
        if enqueued:
            q.enqueue(value)
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("Dequeue"):
            try:
                val = q.dequeue()
                st.success(f"Dequeued: {val}")
            except IndexError:
                st.error("Queue is empty")
    with col2:
        if st.button("Peek"):
            st.info(f"Front: {q.peek()}")
    with col3:
        if st.button("Clear Queue"):
            st.session_state["queue"] = Queue()
            st.experimental_rerun()
    st.write("Size:", q.size())
    st.write("Contents (front → back):", q.to_list())
