# importing streamlit
import streamlit as st

# importing random
import random

# importing time
import time

# importing sys for memory usage
import sys

# page title
st.title("🔷 Selection Sort Visualizer")

# creating random array
if "arr" not in st.session_state:
    st.session_state.arr = [random.randint(10, 99) for _ in range(8)]

# button for new array
if st.button("Generate New Array"):
    st.session_state.arr = [random.randint(10, 99) for _ in range(8)]

# displaying original array
st.write("Original Array:", st.session_state.arr)

# placeholder for visualization
placeholder = st.empty()

# function to draw array
def draw_array(arr, current1=-1, current2=-1, minimum=-1):

    # html for boxes
    boxes = ""

    # looping through array
    for i, value in enumerate(arr):

        # normal color
        color = "#3498db"

        # current comparison color
        if i == current1:
            color = "#e74c3c"

        # second comparison color
        if i == current2:
            color = "#f1c40f"

        # minimum element color
        if i == minimum:
            color = "#2ecc71"

        # creating square boxes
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

# selection sort function
def selection_sort(arr):

    # start execution timer
    start_time = time.time()

    # looping through array
    for i in range(len(arr)):

        # assuming first unsorted element is minimum
        min_index = i

        # inner loop for finding minimum
        for j in range(i + 1, len(arr)):

            # showing comparison
            draw_array(arr, j, i, min_index)

            # 2 second delay
            time.sleep(2)

            # checking for smaller value
            if arr[j] < arr[min_index]:

                # updating minimum index
                min_index = j

                # showing new minimum
                draw_array(arr, j, i, min_index)

                # 2 second delay
                time.sleep(2)

        # swapping values
        arr[i], arr[min_index] = arr[min_index], arr[i]

        # showing swap
        draw_array(arr, i, min_index)

        # 2 second delay
        time.sleep(2)

    # ending execution timer
    end_time = time.time()

    # returning execution time
    return end_time - start_time

# button to start sorting
if st.button("Start Sorting"):

    # copying array
    arr = st.session_state.arr.copy()

    # running selection sort
    execution_time = selection_sort(arr)

    # calculating memory usage
    memory_used = sys.getsizeof(arr)

    # displaying sorted array
    st.success(f"Sorted Array: {arr}")

    # displaying execution time
    st.write(f"⏱️ Execution Time: {execution_time:.2f} seconds")

    # displaying memory usage
    st.write(f"💾 Memory Used: {memory_used} bytes")

    # displaying complexities
    st.info("""
    Time Complexity:
    • Best Case: O(n²)
    • Average Case: O(n²)
    • Worst Case: O(n²)

    Space Complexity:
    • O(1)
    """)

# showing initial array
draw_array(st.session_state.arr)