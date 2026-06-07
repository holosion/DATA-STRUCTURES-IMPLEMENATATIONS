import streamlit as st
import streamlit.components.v1 as components
import time

# page title
st.title("🗂️ Hash Table Visualizer")

# table size
TABLE_SIZE = 10

# creating hash table
if "hash_table" not in st.session_state:

    st.session_state.hash_table = [[] for _ in range(TABLE_SIZE)]

# hash function
def hash_function(key):

    return key % TABLE_SIZE

# function to draw table
def draw_table():

    html = """
    <div style="
        display:grid;
        grid-template-columns:80px 1fr;
        gap:10px;
        width:100%;
        font-family:Arial;
    ">
    """

    # looping through table
    for i, bucket in enumerate(st.session_state.hash_table):

        # converting bucket values
        values = " → ".join(str(x) for x in bucket)

        # color for empty/filled slots
        bg = "#ecf0f1" if len(bucket) == 0 else "#2ecc71"

        text_color = "black" if len(bucket) == 0 else "white"

        html += f"""
        <div style="
            width:70px;
            height:60px;
            background:#3498db;
            color:white;
            display:flex;
            justify-content:center;
            align-items:center;
            font-size:18px;
            font-weight:bold;
            border-radius:8px;
        ">
        {i}
        </div>

        <div style="
            height:60px;
            background:{bg};
            color:{text_color};
            display:flex;
            align-items:center;
            padding-left:15px;
            font-size:18px;
            border-radius:8px;
            border:1px solid #bdc3c7;
        ">
        {values if values else "Empty"}
        </div>
        """

    html += "</div>"

    # displaying full table
    components.html(
        html,
        height=900,
        scrolling=True
    )

# function to show hash calculation
def show_hash_process(key):

    st.subheader("📌 Hash Function")

    st.latex(r"index = key \bmod table\_size")

    st.write(f"Key = {key}")

    st.write(f"Table Size = {TABLE_SIZE}")

    index = key % TABLE_SIZE

    st.write("🧮 Calculation:")

    st.code(f"{key} % {TABLE_SIZE} = {index}")

    st.success(f"📍 Final Index = {index}")

    return index

# insert function
def insert(key):

    index = show_hash_process(key)

    time.sleep(1)

    st.session_state.hash_table[index].append(key)

    st.success(
        f"✅ Inserted {key} at index {index}"
    )

    draw_table()

# search function
def search(key):

    index = show_hash_process(key)

    st.subheader("🔍 Searching Process")

    bucket = st.session_state.hash_table[index]

    # checking empty bucket
    if len(bucket) == 0:

        st.error(
            f"Index {index} is Empty"
        )

        return

    # searching one by one
    for value in bucket:

        st.write(
            f"Checking value {value}..."
        )

        time.sleep(2)

        # found
        if value == key:

            st.success(
                f"✅ {key} Found at index {index}"
            )

            return

    # not found
    st.error(
        f"❌ {key} Not Found"
    )

# delete function
def delete(key):

    index = show_hash_process(key)

    st.subheader("🗑️ Deletion Process")

    bucket = st.session_state.hash_table[index]

    # checking values one by one
    for value in bucket:

        st.write(
            f"Checking value {value}..."
        )

        time.sleep(2)

        # deleting if found
        if value == key:

            bucket.remove(key)

            st.success(
                f"✅ {key} Deleted from index {index}"
            )

            draw_table()

            return

    # not found
    st.error(
        f"❌ {key} Not Found"
    )

# user input
key = st.number_input(
    "Enter Integer Value",
    min_value=0,
    step=1
)

# buttons
col1, col2, col3 = st.columns(3)

# insert button
with col1:

    if st.button("Insert"):

        insert(int(key))

# search button
with col2:

    if st.button("Search"):

        search(int(key))

# delete button
with col3:

    if st.button("Delete"):

        delete(int(key))

# complexity information
st.info("""
📊 Hash Table Complexities

Insertion:
O(1)

Searching:
O(1)

Deletion:
O(1)

Worst Case:
O(n) due to collisions
""")

# displaying table
draw_table()