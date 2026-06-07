# importing streamlit
import streamlit as st

# importing random
import random

# importing time
import time

# importing sys
import sys

# page title
st.title("🔷 Quick Sort Divide & Conquer")

# generating random array
if "arr" not in st.session_state:
    st.session_state.arr = [random.randint(10, 99) for _ in range(8)]

# button for new array
if st.button("Generate New Array"):
    st.session_state.arr = [random.randint(10, 99) for _ in range(8)]

# displaying original array
st.write("Original Array:", st.session_state.arr)

# visualization placeholder
visual = st.empty()

# draw function
def draw_array(arr, pivot=None):

    # html string
    html = ""

    # looping through array
    for value in arr:

        # default color
        color = "#3498db"

        # pivot color
        if value == pivot:
            color = "#e74c3c"

        # creating square box
        html += f"""
        <div style="
            display:inline-flex;
            justify-content:center;
            align-items:center;
            width:60px;
            height:60px;
            margin:5px;
            background:{color};
            color:white;
            font-size:22px;
            font-weight:bold;
            border-radius:10px;
        ">
        {value}
        </div>
        """

    # displaying boxes
    visual.markdown(html, unsafe_allow_html=True)

# quick sort function
def quick_sort(arr, steps):

    # base condition
    if len(arr) <= 1:
        return arr

    # divide step
    steps.append({
        "text": f"🔹 Dividing Array: {arr}",
        "array": arr.copy(),
        "pivot": None
    })

    # selecting pivot
    pivot = arr[-1]

    # pivot step
    steps.append({
        "text": f"🔴 Pivot Selected: {pivot}",
        "array": arr.copy(),
        "pivot": pivot
    })

    # left and right arrays
    left = []
    right = []

    # dividing process
    for value in arr[:-1]:

        # smaller values
        if value < pivot:
            left.append(value)

        # larger values
        else:
            right.append(value)

    # divide result step
    steps.append({
        "text": f"⬅️ Left: {left} | 🔴 Pivot: [{pivot}] | ➡️ Right: {right}",
        "array": arr.copy(),
        "pivot": pivot
    })

    # recursive sorting
    sorted_left = quick_sort(left, steps)

    sorted_right = quick_sort(right, steps)

    # conquer step
    combined = sorted_left + [pivot] + sorted_right

    # conquer result
    steps.append({
        "text": f"✅ Conquering: {combined}",
        "array": combined.copy(),
        "pivot": None
    })

    # returning sorted array
    return combined

# start button
if st.button("Start Quick Sort"):

    # copying array
    arr = st.session_state.arr.copy()

    # steps list
    steps = []

    # starting timer
    start_time = time.time()

    # running quick sort
    sorted_arr = quick_sort(arr, steps)

    # ending timer
    end_time = time.time()

    # execution time
    execution_time = end_time - start_time

    # memory usage
    memory_used = sys.getsizeof(sorted_arr)

    # displaying steps one by one
    for step in steps:

        # showing text
        st.write(step["text"])

        # drawing visualization
        draw_array(step["array"], step["pivot"])

        # delay
        time.sleep(2)

    # final sorted array
    st.success(f"Sorted Array: {sorted_arr}")

    # execution time
    st.write(f"⏱️ Execution Time: {execution_time:.2f} seconds")

    # memory usage
    st.write(f"💾 Memory Used: {memory_used} bytes")

    # complexities
    st.info("""
    Time Complexity:
    • Best Case: O(n log n)
    • Average Case: O(n log n)
    • Worst Case: O(n²)

    Space Complexity:
    • O(log n)
    """)

# initial visualization
draw_array(st.session_state.arr)