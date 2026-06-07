# stack.py

class Stack:
    def __init__(self):
        self.items = []

    # Push (add to top)
    def push(self, item):
        self.items.append(item)

    # Pop (remove from top)
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return "Stack is empty"

    # Peek (view top element)
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return "Stack is empty"

    # Check if empty
    def is_empty(self):
        return len(self.items) == 0

    # Size
    def size(self):
        return len(self.items)

    # Display stack
    def display(self):
        return self.items