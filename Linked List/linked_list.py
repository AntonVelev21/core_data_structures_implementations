class Node:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self, head: Node=None):
        self.head = head
        self.len = 1 if self.head else 0

    # runs in O(1) time complexity in average
    def append(self, value):
        if self.head is None:
            self.head = value

        else:
            node = self.head

            while node.next:
                node = node.next
            node.next = value

        self.len += 1

    # runs in O(1) time complexity in average
    def prepend(self, value):
        if self.head:
            node = self.head
            self.head = value
            self.head.next = node
        else:
            self.head = value

        self.len += 1

    # runs in O(n) time complexity in average
    def insert_after(self, target, value):
        if self.head is None:
            raise ValueError('Inserting into an empty linked list is not possible!')

        if self.head != target and self.head.next is None:
            raise ValueError('The target is not in the linked list!')

        node = self.head
        while True:
            if node!= target:
                if node.next is None:
                    raise ValueError('The target is not in the linked list!')
                node = node.next

            elif node == target:
                old_next = node.next
                node.next = value
                node = node.next
                node.next = old_next
                self.len += 1
                break

    # runs in O(n) time complexity in average
    def delete(self, value):
        if self.head:
            if self.head.value == value:
                if self.head.next is not None:
                    self.head = self.head.next
                else:
                    self.head = None
                self.len += 1

            else:
                if self.head.next:
                    node = self.head
                    while True:
                        if node.next.value == value:
                            node.next = node.next.next
                            self.len += 1
                            break
                        if node.next:
                            node = node.next
                        else:
                            break

    # returns with O(n) time complexity in average
    def find(self, value):
        if self.head:
            node = self.head
            while True:
                if node.value == value:
                    return True
                if node.next is None:
                    return False
                node = node.next

        return False

    # runs in O(n) time complexity in average
    def reverse(self):
        ...


    # runs in O(n) time complexity in average
    def to_list(self):
        array = []
        if self.head:
            node = self.head
            while True:
                array.append(node.value)
                if node.next:
                    node = node.next
                else:
                    break
        return array

    #returns with O(1) time complexity
    def __len__(self):
        return self.len

a = Node(1)
b = Node(2)
c = Node(3)
d = Node(4)
e = Node(4)

ls = LinkedList()
ls.append(a)
ls.append(b)
ls.append(c)
ls.insert_after(b, d)
ls.prepend(e)


print(ls.to_list())
ls.reverse()
print(ls.to_list())




