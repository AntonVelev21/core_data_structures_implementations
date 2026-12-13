class Node:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self, head: Node=None):
        self.head = head


    def append(self, value):
        if self.head is None:
            self.head = value

        else:
            node = self.head

            while node.next:
                node = node.next
            node.next = value

a = Node(1)
b = Node(2)
c = Node(3)

a.next = b
b.next = c

current = a

d = Node(4)

ls = LinkedList()
ls.append(d)

#while current:
#    print(current.value)
#    current = current.next

print(ls.head.next)




