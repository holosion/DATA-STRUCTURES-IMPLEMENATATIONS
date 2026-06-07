# stack_app.py
import streamlit as st
from stack import Stack

st.set_page_config(page_title="Stack Visualizer", layout="centered")

st.title("📚 Stack Data Structure Visualizer")

# Initialize stack in session state
if "stack" not in st.session_state:
    st.session_state.stack = Stack()

stack = st.session_state.stack

# Input section
st.subheader("Enter Value")
value = st.text_input("Value to push")

# Buttons in one row
col1, col2, col3, col4 = st.columns(4)

# Push
with col1:
    if st.button("Push"):
        if value:
            time_taken = stack.push(value)
            st.success(f"Pushed {value}")
            st.write(f"Big O: O(1)")
            st.write(f"Time: {time_taken:.10f} sec")
        else:
            st.warning("Enter a value!")

# Pop
with col2:
    if st.button("Pop"):
        removed, time_taken = stack.pop()
        if removed is None:
            st.warning("Stack is empty!")
        else:
            st.success(f"Popped: {removed}")
            st.write(f"Big O: O(1)")
            st.write(f"Time: {time_taken:.10f} sec")

# Peek
with col3:
    if st.button("Peek"):
        item, time_taken = stack.peek()
        if item is None:
            st.warning("Stack is empty!")
        else:
            st.success(f"Top: {item}")
            st.write(f"Big O: O(1)")
            st.write(f"Time: {time_taken:.10f} sec")

# Size
with col4:
    if st.button("Size"):
        size, time_taken = stack.size()
        st.success(f"Size: {size}")
        st.write(f"Big O: O(1)")
        st.write(f"Time: {time_taken:.10f} sec")

# Display stack
st.subheader("Current Stack")

stack_items = stack.display()

if len(stack_items) == 0:
    st.info("Stack is empty")
else:
    # Show stack (top at the end)
    for i, item in enumerate(reversed(stack_items)):
        st.write(f"{i+1}: {item}")