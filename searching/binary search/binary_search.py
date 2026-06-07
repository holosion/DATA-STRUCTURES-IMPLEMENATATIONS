import streamlit as st
import random
import time
import sys

# APPLICATION TITLE
# =========================
st.title("🔍 Binary Search (Elimination Visualization)")

# =========================
# GENERATE SORTED ARRAY
# =========================
# When the user clicks the button, generate a new sorted list
if st.button("Generate Numbers"):
    # Binary search requires a sorted dataset
    st.session_state.numbers = sorted([random.randint(1, 100) for _ in range(10)])

# Ensure numbers exist when the app first loads
if "numbers" not in st.session_state:
    st.session_state.numbers = sorted([random.randint(1, 100) for _ in range(10)])

# Retrieve stored numbers
numbers = st.session_state.numbers

# Display the original array
st.subheader("Original Array:")
st.write(numbers)

# =========================
# USER INPUT
# =========================
# Target value to be searched
target = st.number_input("Enter number to search:", step=1)

# =========================
# START SEARCH PROCESS
# =========================
if st.button("Start Binary Search"):

    # Initialize search boundaries (start and end indices)
    first = 0
    last = len(numbers) - 1

    # Flag to track if the element is found
    found = False

    # Start measuring execution time
    start_time = time.perf_counter()

    # Estimate memory usage of the list (approximate)
    memory_usage = sys.getsizeof(numbers)

    # Placeholder for dynamic visualization (updates same UI space)
    placeholder = st.empty()

    # =========================
    # BINARY SEARCH LOOP
    # =========================
    # Continue searching while the search space is valid
    while first <= last:

        # Calculate the middle index
        mid = (first + last) // 2

        # Divide array into three parts:
        # Left side, middle element, and right side
        left_part = numbers[first:mid]
        mid_value = numbers[mid]
        right_part = numbers[mid + 1:last + 1]

        # =========================
        # VISUAL REPRESENTATION
        # =========================
        # Show which part of the array is eliminated

        if target < mid_value:
            # If target is smaller → eliminate right side
            visual = (
                f"[{', '.join(map(str, left_part))}] "
                f"👉({mid_value}) "
                f"❌ [{', '.join(map(str, right_part))}]"
            )

        elif target > mid_value:
            # If target is larger → eliminate left side
            visual = (
                f"❌ [{', '.join(map(str, left_part))}] "
                f"👉({mid_value}) "
                f"[{', '.join(map(str, right_part))}]"
            )

        else:
            # Target found at middle
            visual = f"✅ Found: ({mid_value})"

        # Update the UI with current step (replaces previous step)
        placeholder.markdown(visual)

        # Delay to simulate step-by-step animation
        time.sleep(3)

        # =========================
        # SEARCH LOGIC
        # =========================

        # Case 1: Target found
        if mid_value == target:
            found = True
            st.success(f"Found {target} at index {mid}")
            break

        # Case 2: Search left half
        elif target < mid_value:
            last = mid - 1

        # Case 3: Search right half
        else:
            first = mid + 1

    # =========================
    # END OF SEARCH
    # =========================
    end_time = time.perf_counter()

    # If element is not found after loop completes
    if not found:
        st.error(f"{target} not found")

    # =========================
    # PERFORMANCE ANALYSIS
    # =========================
    st.subheader("📊 Analysis")

    # Time complexity explanation
    st.write("Time Complexity:")
    st.write("Best Case: O(1)")
    st.write("Worst Case: O(log n)")

    # Actual execution time
    st.write(f"Execution Time: {end_time - start_time:.6f} seconds")

    # Space complexity (iterative approach uses constant space)
    st.write("Space Complexity: O(1)")

    # Approximate memory usage
    st.write(f"Memory Used: {memory_usage} bytes")





