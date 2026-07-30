class empty(Exception):
    pass

class arrayqueue:
    def __init__(self):
        self._data = []
    def __len__(self):
        return len(self._data)
    def is_empty(self):
        return len(self._data) == 0
    def enqueue(self, e):
        self._data.append(e)
    
    def first(self):
        if self.is_empty():
            raise empty("queue kosong")
        return self._data[0]
    
    def dequeue(self):
        if self.is_empty():
            raise empty("queue kosong")
        return self._data.pop(0)
    
queue = arrayqueue()

queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
queue.enqueue(40)
queue.enqueue(15)

print("elemen depan : ", queue.first())
print("dequeue : ", queue.dequeue())
print("panjang elemen : ", len(queue))
