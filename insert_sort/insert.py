# importing streamlit
import streamlit as st

# importing random
import random

# importing time
import time

# importing sys for memory usage
import sys

# page title
st.title("🔷 Insertion Sort Visualizer")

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
def draw_array(arr, current1=-1, current2=-1):

    # html for boxes
    boxes = ""

    # looping through array
    for i, value in enumerate(arr):

        # normal color
        color = "#3498db"

        # comparison color
        if i == current1:
            color = "#e74c3c"

        # swapping color
        if i == current2:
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

    # showing boxes
    placeholder.markdown(boxes, unsafe_allow_html=True)

# insertion sort function
def insertion_sort(arr):

    # starting execution timer
    start_time = time.time()

    # loop through array
    for i in range(1, len(arr)):

        # current value
        key = arr[i]

        # previous index
        j = i - 1

        # comparison loop
        while j >= 0 and arr[j] > key:

            # showing comparison
            draw_array(arr, j, j + 1)

            # 2 second delay
            time.sleep(2)

            # swapping values
            arr[j + 1] = arr[j]

            # move backward
            j -= 1

            # redraw array
            draw_array(arr, j + 1, j + 2)

            # 2 second delay
            time.sleep(2)

        # inserting key
        arr[j + 1] = key

        # updating visualization
        draw_array(arr, j + 1)

    # ending timer
    end_time = time.time()

    # returning execution time
    return end_time - start_time

# button to start sorting
if st.button("Start Sorting"):

    # copying array
    arr = st.session_state.arr.copy()

    # running insertion sort
    execution_time = insertion_sort(arr)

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
    • Best Case: O(n)
    • Average Case: O(n²)
    • Worst Case: O(n²)

    Space Complexity:
    • O(1)
    """)

# drawing initial array
draw_array(st.session_state.arr)