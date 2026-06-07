import streamlit as st
import random
import time
import sys

st.title("🔍 Ordered Linear Search")

# Generate numbers
if st.button("Generate Numbers"):
    st.session_state.numbers = sorted([random.randint(1, 100) for _ in range(10)])

if "numbers" not in st.session_state:
    st.session_state.numbers = sorted([random.randint(1, 100) for _ in range(10)])

numbers = st.session_state.numbers

st.subheader("Ordered Numbers:")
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

        # 🔥 Early stopping (key difference)
        if num > target:
            st.warning("⛔ Stopped early (number exceeded target)")
            break

    end_time = time.perf_counter()

    if not found:
        st.error(f"❌ {target} not found")

    # Results
    st.subheader("📊 Analysis")
    st.write("Time Complexity: O(n)")
    st.write("Best Case: O(1)")
    st.write("Note: Early stopping improves average case")
    st.write(f"Execution Time: {end_time - start_time:.6f} seconds")
    st.write("Space Complexity: O(n)")
    st.write(f"Memory Used: {memory_usage} bytes")