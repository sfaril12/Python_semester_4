class empty(Exception):
    pass

class arrayqueue:
    default_capacity = 5
    
    def __init__(self):
        self._data = [None] * arrayqueue.default_capacity
        self._size = 0
        self._front = 0
    
    def __len__(self):
        return self._size
    
    def is_empty(self):
        return self._size == 0
    
    def first(self):
        if self.is_empty():
            raise empty ('queque is empty')
        return self._data[self._front]
    def dequeue(self):
        if self.is_empty():
            raise empty ('queque is empty')
        answer = self._data[self._front]
        self._data[self._front] = None
        self._front = (self._front + 1) % len(self._data)
        self._size -= 1
        return answer
    def enqueue(self, e):
        if self._size == len(self._data):
            self._resize(2*len(self._data))
        avail = (self._front + self._size) % len(self._data)
        self._data[avail] = e
        self._size += 1
    
    def _resize(self, cap):
        old = self._data
        self._data = [None] * cap
        walk = self._front
        for k in range(self._size):
            self._data[k] = old[walk]
            walk = (1+walk) % len(old)
        self._front = 0
        
    def __str__(self):
        result = []
        walk = self._front
        
        for i in range (self._size):
            result.append(str(self._data[walk]))
            walk = (walk + 1) % len(self._data)
        
        return '<'+', '.join(result) + '>'
q = arrayqueue()
q.enqueue(5)
q.enqueue(7)
q.enqueue(9)
q.enqueue(2)
q.enqueue(6)
q.enqueue(4)

print("q : ", q)
print("length : ", len(q))
print("remove : ", q.dequeue())
print("q : ", q)
print("remove : ", q.dequeue())
print("q : ", q)
q.enqueue(2)
q.enqueue(3)
q.enqueue(22)
print("q : ", q)