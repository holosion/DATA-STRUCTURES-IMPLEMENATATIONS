import streamlit as st

from queue1 import Queue
if 'queue' not in st.session_state:
    st.session_state.queue = Queue()
    
queue = st.session_state.queue
st.title('Implementation of a Queue Data Structure')

value = st.text_input('enter value to enqueue')
col1, col2, col3, = st.columns(3)

#push
if col1.button('enqueue'):
    if value:
        queue.enqueue(value)
        st.success(f'enqueued {value}')
    else:
        st.warning('enter a value first!')
        
        
if col2.button('dequeue'):
    queue.dequeue()
    st.info(f'dequeued: {value}')
    
if col3.button('peek'):
    result = queue.peek()
    st.info(f'front element: {result}')
    
st.subheader('current queue:')
st.subheader('current queue')
st.write(queue.items)