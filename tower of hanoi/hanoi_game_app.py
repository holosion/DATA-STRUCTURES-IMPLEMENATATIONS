# hanoi_game_app.py

import streamlit as st
import time
from hanoi_visual import solve_hanoi, apply_move

st.set_page_config(page_title="Hanoi Game", layout="centered")

st.title("🗼 Tower of Hanoi Game")

# Initialize state
if "rods" not in st.session_state:
    st.session_state.rods = {"A": [], "B": [], "C": []}
    st.session_state.moves = []
    st.session_state.step = 0

# Select disks
n = st.slider("Number of disks", 1, 6, 3)

# Initialize rods
if st.button("Start Game"):
    st.session_state.rods = {
        "A": list(range(n, 0, -1)),
        "B": [],
        "C": []
    }
    st.session_state.moves = []
    st.session_state.step = 0

    solve_hanoi(n, "A", "B", "C", st.session_state.moves)

# Function to display rods visually
def display_rods(rods):
    st.subheader("Poles")

    cols = st.columns(3)

    for i, rod_name in enumerate(["A", "B", "C"]):
        with cols[i]:
            st.write(f"Rod {rod_name}")
            
            # Draw disks (top to bottom)
            for disk in reversed(rods[rod_name]):
                st.markdown(
                    f"<div style='text-align:center; background-color:lightblue; margin:4px; padding:6px; border-radius:5px;'>Disk {disk}</div>",
                    unsafe_allow_html=True
                )

# Show rods
display_rods(st.session_state.rods)

# Controls
col1, col2 = st.columns(2)

# Next move (step-by-step)
with col1:
    if st.button("Next Move"):
        if st.session_state.step < len(st.session_state.moves):
            move = st.session_state.moves[st.session_state.step]
            apply_move(st.session_state.rods, move)
            st.session_state.step += 1

# Auto play
with col2:
    if st.button("Auto Play"):
        for move in st.session_state.moves:
            apply_move(st.session_state.rods, move)
            time.sleep(0.5)
            st.rerun()

# Show step info
st.write(f"Step: {st.session_state.step} / {len(st.session_state.moves)}")