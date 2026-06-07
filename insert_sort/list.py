# importing streamlit
import streamlit as st

# importing random
import random

# importing time
import time

# page title
st.title("🔗 Linked List Sorting Visualizer")

# node class
class Node:

    # constructor
    def __init__(self, data):

        # storing value
        self.data = data

        # next pointer
        self.next = None

# linked list class
class LinkedList:

    # constructor
    def __init__(self):

        # head pointer
        self.head = None

    # insert function
    def insert(self, data):

        # creating new node
        new_node = Node(data)

        # checking empty list
        if self.head is None:
            self.head = new_node
            return

        # traversing list
        current = self.head

        while current.next:
            current = current.next

        # inserting node
        current.next = new_node

    # convert linked list to python list
    def to_list(self):

        # empty array
        arr = []

        # starting node
        current = self.head

        # traversal
        while current:

            arr.append(current.data)

            current = current.next

        return arr

# creating linked list
ll = LinkedList()

# generating random values
values = [random.randint(10, 99) for _ in range(8)]

# inserting values
for value in values:
    ll.insert(value)

# displaying original linked list
st.write("Original Linked List:")
st.write(ll.to_list())

# placeholder
placeholder = st.empty()

# draw function
def draw_list(arr, current1=-1, current2=-1):

    # html string
    html = ""

    # looping through values
    for i, value in enumerate(arr):

        # default color
        color = "#3498db"

        # current node
        if i == current1:
            color = "#e74c3c"

        # second node
        if i == current2:
            color = "#2ecc71"

        # linked list box
        html += f"""
        <div style="
            display:inline-flex;
            justify-content:center;
            align-items:center;
            width:60px;
            height:60px;
            background:{color};
            color:white;
            margin:5px;
            border-radius:10px;
            font-size:22px;
            font-weight:bold;
        ">
        {value}
        </div>
        ➡️
        """

    # displaying linked list
    placeholder.markdown(html, unsafe_allow_html=True)

# insertion sort
def insertion_sort(arr):

    st.subheader("🔹 Insertion Sort")

    for i in range(1, len(arr)):

        key = arr[i]

        j = i - 1

        while j >= 0 and arr[j] > key:

            arr[j + 1] = arr[j]

            draw_list(arr, j, j + 1)

            time.sleep(1)

            j -= 1

        arr[j + 1] = key

        draw_list(arr, j + 1)

        time.sleep(1)

    st.success(f"Sorted: {arr}")

# selection sort
def selection_sort(arr):

    st.subheader("🔹 Selection Sort")

    for i in range(len(arr)):

        min_index = i

        for j in range(i + 1, len(arr)):

            draw_list(arr, j, min_index)

            time.sleep(1)

            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

        draw_list(arr, i, min_index)

        time.sleep(1)

    st.success(f"Sorted: {arr}")

# bubble sort
def bubble_sort(arr):

    st.subheader("🔹 Bubble Sort")

    for i in range(len(arr)):

        for j in range(len(arr) - i - 1):

            draw_list(arr, j, j + 1)

            time.sleep(1)

            if arr[j] > arr[j + 1]:

                arr[j], arr[j + 1] = arr[j + 1], arr[j]

                draw_list(arr, j, j + 1)

                time.sleep(1)

    st.success(f"Sorted: {arr}")

# merge sort
def merge_sort(arr):

    # base condition
    if len(arr) <= 1:
        return arr

    # middle index
    mid = len(arr) // 2

    # dividing
    left = merge_sort(arr[:mid])

    right = merge_sort(arr[mid:])

    # merging
    result = []

    i = 0
    j = 0

    while i < len(left) and j < len(right):

        draw_list(left + right)

        time.sleep(1)

        if left[i] < right[j]:

            result.append(left[i])
            i += 1

        else:

            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

# quick sort
def quick_sort(arr):

    # base condition
    if len(arr) <= 1:
        return arr

    # pivot
    pivot = arr[-1]

    left = []
    right = []

    # dividing
    for value in arr[:-1]:

        draw_list(arr)

        time.sleep(1)

        if value < pivot:
            left.append(value)

        else:
            right.append(value)

    # recursion
    left = quick_sort(left)

    right = quick_sort(right)

    # combining
    return left + [pivot] + right

# insertion sort button
if st.button("Run Insertion Sort"):

    insertion_sort(ll.to_list().copy())

# selection sort button
if st.button("Run Selection Sort"):

    selection_sort(ll.to_list().copy())

# bubble sort button
if st.button("Run Bubble Sort"):

    bubble_sort(ll.to_list().copy())

# merge sort button
if st.button("Run Merge Sort"):

    sorted_arr = merge_sort(ll.to_list().copy())

    draw_list(sorted_arr)

    st.success(f"Sorted: {sorted_arr}")

# quick sort button
if st.button("Run Quick Sort"):

    sorted_arr = quick_sort(ll.to_list().copy())

    draw_list(sorted_arr)

    st.success(f"Sorted: {sorted_arr}")

# initial linked list
draw_list(ll.to_list())