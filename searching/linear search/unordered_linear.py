import streamlit as st
import random
import time
import sys

st.title("🔍 Unordered Linear Search")

# Generate numbers
if st.button("Generate Numbers"):
    st.session_state.numbers = [random.randint(1, 100) for _ in range(10)]

if "numbers" not in st.session_state:
    st.session_state.numbers = [random.randint(1, 100) for _ in range(10)]

numbers = st.session_state.numbers

st.subheader("Numbers:")
st.write(numbers)

# Input target
target = st.number_input("Enter number to search:", step=1)

# Start search
if st.button("Start Search"):

    start_time = time.perf_counter()
    memory_usage = sys.getsizeof(numbers)

    found = False

    for i, num in enumerate(numbers):
        st.write(f"Checking index {i}: {num}")
        time.sleep(0.3)

        if num == target:
            st.success(f"✅ Found {target} at index {i}")
            found = True
            break

    end_time = time.perf_counter()

    if not found:
        st.error(f"❌ {target} not found")

    # Results
    st.subheader("📊 Analysis")
    st.write("Time Complexity: O(n)")
    st.write("Best Case: O(1)")
    st.write(f"Execution Time: {end_time - start_time:.6f} seconds")
    st.write("Space Complexity: O(n)")
    st.write(f"Memory Used: {memory_usage} bytes")