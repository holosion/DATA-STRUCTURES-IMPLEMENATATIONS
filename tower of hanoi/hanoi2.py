import streamlit as st
import time
import sys

# ---------------- PAGE TITLE ----------------
st.set_page_config(page_title="Tower of Hanoi", layout="wide")

st.title("🗼 Tower of Hanoi Game")
st.write("Drag and drop disks mentally by clicking buttons below 👇")

# ---------------- USER INPUT ----------------
num_disks = st.slider(
    "Select Number of Disks",
    min_value=3,
    max_value=6,
    value=3
)

# ---------------- SESSION STATE ----------------
if "initialized" not in st.session_state:

    st.session_state.A = list(range(num_disks, 0, -1))
    st.session_state.B = []
    st.session_state.C = []

    st.session_state.moves = 0
    st.session_state.selected = None
    st.session_state.start_time = time.time()

    st.session_state.initialized = True
    st.session_state.current_disks = num_disks

# reset if disks changed
if st.session_state.current_disks != num_disks:

    st.session_state.A = list(range(num_disks, 0, -1))
    st.session_state.B = []
    st.session_state.C = []

    st.session_state.moves = 0
    st.session_state.selected = None
    st.session_state.start_time = time.time()

    st.session_state.current_disks = num_disks

# ---------------- DRAW TOWERS ----------------
def draw_tower(name, tower, color):

    st.markdown(f"### Rod {name}")

    st.markdown(
        """
        <div style='
            height:300px;
            display:flex;
            flex-direction:column-reverse;
            align-items:center;
            justify-content:flex-start;
            border:3px solid gray;
            border-radius:10px;
            padding:10px;
            background:#f4f4f4;
        '>
        """,
        unsafe_allow_html=True
    )

    # draw disks
    for disk in tower:

        width = disk * 40

        st.markdown(
            f"""
            <div style="
                width:{width}px;
                height:35px;
                background:{color};
                margin:5px;
                border-radius:10px;
                text-align:center;
                line-height:35px;
                color:white;
                font-weight:bold;
                font-size:18px;
            ">
            {disk}
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- MOVE FUNCTION ----------------
def move_disk(source, destination):

    rods = {
        "A": st.session_state.A,
        "B": st.session_state.B,
        "C": st.session_state.C
    }

    source_rod = rods[source]
    destination_rod = rods[destination]

    # empty source
    if len(source_rod) == 0:

        st.error("❌ Source Rod is Empty")
        return

    disk = source_rod[-1]

    # valid move check
    if len(destination_rod) == 0 or destination_rod[-1] > disk:

        destination_rod.append(source_rod.pop())

        st.session_state.moves += 1

        st.success(
            f"✅ Moved Disk {disk} "
            f"from {source} ➜ {destination}"
        )

    else:

        st.error(
            "❌ Cannot place larger disk "
            "on smaller disk"
        )

# ---------------- DISPLAY TOWERS ----------------
col1, col2, col3 = st.columns(3)

with col1:

    draw_tower("A", st.session_state.A, "#3498db")

with col2:

    draw_tower("B", st.session_state.B, "#2ecc71")

with col3:

    draw_tower("C", st.session_state.C, "#e74c3c")

# ---------------- CONTROLS ----------------
st.subheader("🎮 Move Disks")

move_col1, move_col2, move_col3 = st.columns(3)

with move_col1:

    source = st.selectbox(
        "Select Source Rod",
        ["A", "B", "C"]
    )

with move_col2:

    destination = st.selectbox(
        "Select Destination Rod",
        ["A", "B", "C"],
        index=1
    )

with move_col3:

    if st.button("Move Disk"):

        if source == destination:

            st.error(
                "❌ Source and Destination "
                "cannot be the same"
            )

        else:

            move_disk(source, destination)

# ---------------- GAME COMPLETE ----------------
if len(st.session_state.C) == num_disks or \
   len(st.session_state.B) == num_disks:

    end_time = time.time()

    execution_time = (
        end_time - st.session_state.start_time
    )

    memory_used = sys.getsizeof(
        st.session_state
    )

    st.balloons()

    st.success(
        "🎉 Congratulations! "
        "You Completed the Tower of Hanoi!"
    )

    st.subheader("📊 Game Statistics")

    st.write(
        f"🟢 Total Moves: "
        f"{st.session_state.moves}"
    )

    st.write(
        f"⏱️ Total Time: "
        f"{execution_time:.2f} seconds"
    )

    st.write(
        f"💾 Memory Used: "
        f"{memory_used} bytes"
    )

# ---------------- COMPLEXITIES ----------------
st.info(f"""
📘 Tower of Hanoi Complexities

Minimum Moves Required:
2ⁿ - 1

For {num_disks} disks:
{(2**num_disks)-1} moves

Time Complexity:
O(2ⁿ)

Space Complexity:
O(n)

Where:
n = Number of Disks
""")