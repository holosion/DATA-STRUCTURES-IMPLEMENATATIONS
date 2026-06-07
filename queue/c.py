import streamlit as st

# -----------------------------
# Circular Queue Class
# -----------------------------
class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1

    def is_full(self):
        return (self.rear + 1) % self.size == self.front

    def is_empty(self):
        return self.front == -1

    def enqueue(self, value):
        if self.is_full():
            return "Queue is FULL!"

        if self.is_empty():
            self.front = self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.size

        self.queue[self.rear] = value
        return f"Inserted {value}"

    def dequeue(self):
        if self.is_empty():
            return "Queue is EMPTY!"

        value = self.queue[self.front]

        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size

        return f"Removed {value}"

    def get_queue(self):
        if self.is_empty():
            return []

        result = []
        i = self.front
        while True:
            result.append(self.queue[i])
            if i == self.rear:
                break
            i = (i + 1) % self.size
        return result


# -----------------------------
# Streamlit UI
# -----------------------------
st.title("🔁 Circular Queue Visualizer")

# Initialize queue in session state
if "cq" not in st.session_state:
    st.session_state.cq = CircularQueue(5)

cq = st.session_state.cq

# Input section
value = st.text_input("Enter value to enqueue:")

col1, col2 = st.columns(2)

with col1:
    if st.button("Enqueue"):
        if value:
            msg = cq.enqueue(value)
            st.success(msg)
        else:
            st.warning("Enter a value!")

with col2:
    if st.button("Dequeue"):
        msg = cq.dequeue()
        if "Removed" in msg:
            st.success(msg)
        else:
            st.error(msg)

# -----------------------------
# Display Queue
# -----------------------------
st.subheader("📦 Current Queue State")

queue_list = cq.get_queue()

if queue_list:
    st.write("➡️ Front →", " | ".join(map(str, queue_list)), "← Rear")
else:
    st.info("Queue is empty")

# -----------------------------
# Debug Info (optional for learning)
# -----------------------------
st.write("Front pointer:", cq.front)
st.write("Rear pointer:", cq.rear)