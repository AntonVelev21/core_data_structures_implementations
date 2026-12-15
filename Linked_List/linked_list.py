class Node:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self, head: Node=None):
        self.head = head

    # runs in O(n) time complexity in average
    def append(self, value):
        new_node = Node(value=value)

        if self.head is None:
            self.head = new_node

        else:
            node = self.head

            while node.next:
                node = node.next
            node.next = new_node


    # runs in O(1) time complexity in average
    def prepend(self, value):
        new_node = Node(value=value)

        if self.head:
            node = self.head
            self.head = new_node
            self.head.next = node
        else:
            self.head = new_node


    # runs in O(n) time complexity in average
    def insert_after(self, target, value):
        new_node = Node(value=value)

        if self.head is None:
            raise ValueError('Inserting into an empty linked list is not possible!')

        if self.head.value != target and self.head.next is None:
            raise ValueError('The target is not in the linked list!')

        node = self.head
        while True:
            if node.value != target:
                if node.next is None:
                    raise ValueError('The target is not in the linked list!')
                node = node.next

            elif node.value == target:
                old_next = node.next
                node.next = new_node
                node = node.next
                node.next = old_next
                break

    # runs in O(n) time complexity in average
    def delete(self, value):
        if self.head:
            if self.head.value == value:
                if self.head.next is not None:
                    self.head = self.head.next
                else:
                    self.head = None

            else:
                if self.head.next:
                    node = self.head
                    while node.next:
                        if node.next.value == value:
                            if node.next.next:
                                node.next = node.next.next
                            else:
                                node.next = None
                            break

                        node = node.next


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
        def helper(node):
            # base case: empty list or last node
            if node is None or node.next is None:
                return node

            # reverse everything after this node; new_head is the old last node
            new_head = helper(node.next)

            # node.next is now the tail of the reversed piece, so point it back at node
            node.next.next = node
            # cut node's old forward link, otherwise you'd get a cycle
            node.next = None

            return new_head

        self.head = helper(self.head)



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

    #returns with O(n) time complexity
    def __len__(self):
        list_len = 0
        if self.head:
            node = self.head
            list_len += 1
            while node.next:
                list_len += 1
                node = node.next

        return list_len