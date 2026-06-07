#making a queue data structure using lists
class Queue:
    def __init__(self):
        self.items = []
        
    def enqueue(self, item):
        self.items.append(item)
        
    def dequeue(self):
        self.items.pop(0)
        
    def peek(self):
        return self.items[0]
    
    def is_empty(self):
        if len(self.items) == 0:
            print('queue is empty')
        else:
            print('this queue consists of items')
            
    def display(self):
        return self.items