import streamlit as st
from stack import Stack

# create ONE persistent stack using session state
if "stack" not in st.session_state:
    st.session_state.stack = Stack()

stack = st.session_state.stack

# Title
st.title("📚 Stack Implementation (Using Streamlit)")

# Input field
value = st.text_input("Enter value to push")

# Buttons
col1, col2, col3 = st.columns(3)

# PUSH
if col1.button("Push"):
    if value:
        stack.push(value)
        st.success(f"Pushed {value}")
    else:
        st.warning("Enter a value first!")
        st.balloons()

# POP
if col2.button("Pop"):
    result = stack.pop()
    st.info(f"Popped: {result}")

# PEEK
if col3.button("Peek"):
    result = stack.peek()
    st.info(f"Top element: {result}")

# Display stack
st.subheader("Current Stack:")
st.write(stack.display())