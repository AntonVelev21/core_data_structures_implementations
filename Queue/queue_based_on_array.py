class Queue:
    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError('capacity must be at least 1')
        self._capacity = capacity
        self._list = [None] * capacity
        self._head = 0
        self._queue_size = 0


    def enqueue(self, value):
        if self._capacity > self._queue_size:
            back = (self._head + self._queue_size) % self._capacity
            self._list[back] = value
            self._queue_size += 1
        #To do: implement resize functionality
        else:
            raise IndexError('You can not use enqueue() on a full queue!')


    def dequeue(self):
        if self._queue_size != 0:
            item = self._list[self._head]
            self._list[self._head] = None
            self._head = (self._head + 1) % self._capacity
            self._queue_size -= 1
            return item

        else:
            raise IndexError('You can not use dequeue() on an empty queue!')


    def front(self):
        if self._queue_size != 0:
            return self._list[self._head]

        raise IndexError('You can not use front() on an empty queue!')


    def is_empty(self):
        return self._queue_size == 0


    def size(self):
        return self._queue_size
