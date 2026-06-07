import streamlit as st
import time
import sys

# page title
st.title("🗼 Tower of Hanoi Visualizer")

# number of disks
n = st.slider(
    "Select Number of Disks",
    3,
    6,
    3
)

# source rod
source = st.selectbox(
    "Select Source Rod",
    ["A", "B", "C"]
)

# destination rod
destination = st.selectbox(
    "Select Destination Rod",
    ["A", "B", "C"],
    index=2
)

# checking invalid rods
if source == destination:

    st.error("❌ Source and Destination cannot be the same")

    st.stop()

# helper rod
rods = ["A", "B", "C"]

for rod in rods:

    if rod != source and rod != destination:

        helper = rod

# towers dictionary
towers = {
    "A": [],
    "B": [],
    "C": []
}

# putting disks in source rod
towers[source] = list(range(n, 0, -1))

# placeholders
tower_placeholder = st.empty()
step_placeholder = st.empty()

# move counter
move_count = 0

# function to display towers visually
def show_towers():

    with tower_placeholder.container():

        col1, col2, col3 = st.columns(3)

        # rod A
        with col1:

            st.subheader("Rod A")

            st.write("│")

            for disk in reversed(towers["A"]):

                st.markdown(
                    f"""
                    <div style="
                        background-color:#3498db;
                        width:{disk * 40}px;
                        height:30px;
                        margin:8px auto;
                        border-radius:10px;
                        text-align:center;
                        color:white;
                        font-weight:bold;
                        line-height:30px;
                    ">
                    Disk {disk}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.write("════════════")

        # rod B
        with col2:

            st.subheader("Rod B")

            st.write("│")

            for disk in reversed(towers["B"]):

                st.markdown(
                    f"""
                    <div style="
                        background-color:#2ecc71;
                        width:{disk * 40}px;
                        height:30px;
                        margin:8px auto;
                        border-radius:10px;
                        text-align:center;
                        color:white;
                        font-weight:bold;
                        line-height:30px;
                    ">
                    Disk {disk}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.write("════════════")

        # rod C
        with col3:

            st.subheader("Rod C")

            st.write("│")

            for disk in reversed(towers["C"]):

                st.markdown(
                    f"""
                    <div style="
                        background-color:#e74c3c;
                        width:{disk * 40}px;
                        height:30px;
                        margin:8px auto;
                        border-radius:10px;
                        text-align:center;
                        color:white;
                        font-weight:bold;
                        line-height:30px;
                    ">
                    Disk {disk}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.write("════════════")

# tower of hanoi algorithm
def hanoi(disks, source_rod, helper_rod, destination_rod):

    global move_count

    # base case
    if disks == 1:

        disk = towers[source_rod].pop()

        towers[destination_rod].append(disk)

        move_count += 1

        step_placeholder.write(
            f"Step {move_count}: "
            f"Move Disk {disk} "
            f"from {source_rod} ➜ {destination_rod}"
        )

        show_towers()

        time.sleep(2)

        return

    # recursive call 1
    hanoi(
        disks - 1,
        source_rod,
        destination_rod,
        helper_rod
    )

    # move largest disk
    disk = towers[source_rod].pop()

    towers[destination_rod].append(disk)

    move_count += 1

    step_placeholder.write(
        f"Step {move_count}: "
        f"Move Disk {disk} "
        f"from {source_rod} ➜ {destination_rod}"
    )

    show_towers()

    time.sleep(2)

    # recursive call 2
    hanoi(
        disks - 1,
        helper_rod,
        source_rod,
        destination_rod
    )

# showing initial towers
show_towers()

# start button
if st.button("▶ Start Simulation"):

    # resetting towers
    towers = {
        "A": [],
        "B": [],
        "C": []
    }

    towers[source] = list(range(n, 0, -1))

    move_count = 0

    # start time
    start_time = time.time()

    # running algorithm
    hanoi(
        n,
        source,
        helper,
        destination
    )

    # end time
    end_time = time.time()

    # execution time
    execution_time = end_time - start_time

    # memory used
    memory_used = sys.getsizeof(towers)

    # success message
    st.success("✅ Tower Completed!")

    # statistics
    st.subheader("📊 Statistics")

    st.write(f"🟢 Total Moves: {move_count}")

    st.write(
        f"⏱️ Execution Time: "
        f"{execution_time:.2f} seconds"
    )

    st.write(
        f"💾 Memory Used: "
        f"{memory_used} bytes"
    )

    # complexities
    st.info(f"""
    Time Complexity:
    O(2^{n} - 1)

    Space Complexity:
    O(n)
    """)