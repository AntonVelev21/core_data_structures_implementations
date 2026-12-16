from Linked_List.linked_list import LinkedList, Node


class Stack:
    def __init__(self):
        self._list = LinkedList()
        self.stack_size = 0


    def push(self, value):
        node = Node(value)
        if self._list.head:
            node.next = self._list.head

        self._list.head = node
        self.stack_size += 1


    def pop(self):
        if self._list.head:
            returned = self._list.head
            if self._list.head.next:
                self._list.head = self._list.head.next
            else:
                self._list.head = None

            self.stack_size -= 1
            return returned.value
        else:
            raise IndexError('Can not use pop() on an empty stack!')

    def peek(self):
        if self._list.head:
            return self._list.head.value

        raise IndexError('Can not use peek() on an empty stack!')


    def is_empty(self):
        return self._list.head is None


    def size(self):
        return self.stack_size
