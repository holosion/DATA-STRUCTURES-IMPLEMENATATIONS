# stack.py
import time

class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        start = time.perf_counter()
        self.items.append(item)
        end = time.perf_counter()
        return end - start  # time taken

    def pop(self):
        start = time.perf_counter()
        if not self.is_empty():
            removed = self.items.pop()
        else:
            removed = None
        end = time.perf_counter()
        return removed, end - start

    def peek(self):
        start = time.perf_counter()
        item = None
        if not self.is_empty():
            item = self.items[-1]
        end = time.perf_counter()
        return item, end - start

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        start = time.perf_counter()
        size = len(self.items)
        end = time.perf_counter()
        return size, end - start

    def display(self):
        return self.items.copy()