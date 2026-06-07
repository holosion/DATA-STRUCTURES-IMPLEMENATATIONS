import time

class Stack:
    def __init__(self):
        self._items = []

    def _track_operation(self, func, *args, **kwargs):
        """Measures the execution time of an operation in milliseconds."""
        start = time.perf_counter_ns()
        result = func(*args, **kwargs)
        end = time.perf_counter_ns()
        duration_ms = (end - start) / 1_000_000.0
        return result, duration_ms

    def push(self, item):
        def _push():
            self._items.append(item)
            return item
            
        result, duration = self._track_operation(_push)
        return {"action": "push", "time_ms": duration, "time_complexity": "O(1)", "space_complexity": "O(1) per item"}

    def pop(self):
        def _pop():
            if not self._items:
                return None
            return self._items.pop()
            
        item, duration = self._track_operation(_pop)
        if item is None:
            return None, {"action": "pop", "time_ms": duration, "time_complexity": "O(1)", "space_complexity": "O(1)", "error": "Stack Underflow"}
            
        return item, {"action": "pop", "time_ms": duration, "time_complexity": "O(1)", "space_complexity": "O(1)"}

    def peek(self):
        def _peek():
            if not self._items:
                return None
            return self._items[-1]
            
        item, duration = self._track_operation(_peek)
        if item is None:
            return None, {"action": "peek", "time_ms": duration, "time_complexity": "O(1)", "space_complexity": "O(1)", "error": "Stack is empty"}
            
        return item, {"action": "peek", "time_ms": duration, "time_complexity": "O(1)", "space_complexity": "O(1)"}

    def is_empty(self):
        def _empty():
            return len(self._items) == 0
            
        result, duration = self._track_operation(_empty)
        return result, {"action": "is_empty", "time_ms": duration, "time_complexity": "O(1)", "space_complexity": "O(1)"}

    def get_size(self):
        def _size():
            return len(self._items)
            
        result, duration = self._track_operation(_size)
        return result, {"action": "get_size", "time_ms": duration, "time_complexity": "O(1)", "space_complexity": "O(1)"}

    def get_all(self):
        def _all():
            return list(self._items)  # Copy of the list
            
        result, duration = self._track_operation(_all)
        return result, {"action": "get_all", "time_ms": duration, "time_complexity": "O(N)", "space_complexity": "O(N)"}
