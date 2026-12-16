from Linked_List.linked_list import Node, LinkedList

class Queue:
    def __init__(self, tail: Node=None):
        self.tail = tail
        self.queue_size = 0
        self._list = LinkedList()


    def enqueue(self, value):
        new_tail = Node(value)
        if self.tail:
            self.tail.next = new_tail
            if not self._list.head:
                self._list.head = self.tail
        else:
            if not self._list.head:
                self._list.head = new_tail
        self.tail = new_tail
        self.queue_size += 1


    def dequeue(self):
        if self._list.head:
            value = self._list.head.value
            if self._list.head.next:
                self._list.head = self._list.head.next
            else:
                self._list.head = None
                self.tail = None

            self.queue_size -= 1
            return value

        raise IndexError('You can not use dequeue() on an empty queue!')


    def front(self):
        if self._list.head:
            return self._list.head.value

        raise IndexError('You can not use front() on an empty queue!')


    def is_empty(self):
        return self._list.head is None


    def size(self):
        return self.queue_size


