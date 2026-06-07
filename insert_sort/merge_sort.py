# importing streamlit
import streamlit as st

# importing random
import random

# importing time
import time

# importing sys
import sys

# page title
st.title("🔷 Merge Sort Breakdown Visualizer")

# creating random array
if "arr" not in st.session_state:
    st.session_state.arr = [random.randint(10, 99) for _ in range(8)]

# button for new array
if st.button("Generate New Array"):
    st.session_state.arr = [random.randint(10, 99) for _ in range(8)]

# displaying original array
st.write("Original Array:", st.session_state.arr)

# placeholder
placeholder = st.empty()

# function to display array boxes
def draw_array(arr, color="#3498db"):

    # html boxes
    boxes = ""

    # looping through array
    for value in arr:

        # creating square box
        boxes += f"""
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
    placeholder.markdown(boxes, unsafe_allow_html=True)

# merge sort function
def merge_sort(arr):

    # showing current division
    st.write(f"🔹 Dividing: {arr}")

    # drawing current array
    draw_array(arr, "#e67e22")

    # 2 second delay
    time.sleep(2)

    # base condition
    if len(arr) <= 1:
        return arr

    # middle index
    mid = len(arr) // 2

    # dividing left half
    left = merge_sort(arr[:mid])

    # dividing right half
    right = merge_sort(arr[mid:])

    # empty merged array
    merged = []

    # indexes
    i = 0
    j = 0

    # merging process
    while i < len(left) and j < len(right):

        # comparison delay
        time.sleep(2)

        # comparing values
        if left[i] < right[j]:

            # adding smaller value
            merged.append(left[i])

            # moving left index
            i += 1

        else:

            # adding smaller value
            merged.append(right[j])

            # moving right index
            j += 1

        # showing merging
        draw_array(merged, "#2ecc71")

    # remaining left elements
    while i < len(left):

        # adding element
        merged.append(left[i])

        # moving index
        i += 1

        # updating visualization
        draw_array(merged, "#2ecc71")

        # delay
        time.sleep(2)

    # remaining right elements
    while j < len(right):

        # adding element
        merged.append(right[j])

        # moving index
        j += 1

        # updating visualization
        draw_array(merged, "#2ecc71")

        # delay
        time.sleep(2)

    # showing merged result
    st.write(f"✅ Merging: {merged}")

    # drawing merged array
    draw_array(merged, "#2ecc71")

    # 2 second delay
    time.sleep(2)

    # returning merged array
    return merged

# start sorting button
if st.button("Start Merge Sort"):

    # copying array
    arr = st.session_state.arr.copy()

    # starting timer
    start_time = time.time()

    # running merge sort
    sorted_arr = merge_sort(arr)

    # ending timer
    end_time = time.time()

    # execution time
    execution_time = end_time - start_time

    # memory usage
    memory_used = sys.getsizeof(sorted_arr)

    # displaying sorted array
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
    • Worst Case: O(n log n)

    Space Complexity:
    • O(n)
    """)

# drawing initial array
draw_array(st.session_state.arr)