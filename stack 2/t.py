import time   

def measure_push_time(stack, value):
    start = time.time()
    stack.append(value)
    end = time.time()
    return end - start


def  measure_pop_time(stack):
    start = time.time()
    if stack is not None:
        stack.pop()
    end = time.time()
    return end - start

def peek_time(stack):
    start = time.time()
    if stack is not None and len(stack) > 0:
        stack[-1]
    end = time.time()
    return end - start

