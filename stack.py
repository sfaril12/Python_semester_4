class  empty(Exception):
    pass

class arraystack:
    def __init__(self):
        self._data = []
        
    def __len__(self):
        return len(self._data)
    def is_empty(self):
        return len(self._data) == 0
    def push(self, e):
        self._data.append(e)
    def top(self):
        if self.is_empty():
            raise empty('stack is empty')
        return self._data[-1]
    def pop(self):
        if self.is_empty():
            raise empty('stack is empty')
        return self._data.pop()
    def __str__(self):
        return ''.join(str(self._data)) + '>'
    
        
    
s = arraystack()

s.push(5)
s.push(3)

print("stack length : ", len(s))
print('s : ', s)
print("pop : ", s.pop())
print("stack length : ", len(s))
print("pop : ", s.pop())
print("is stack empty ? ", s.is_empty())

