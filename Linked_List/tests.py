from unittest import TestCase
from Linked_List.linked_list import LinkedList, Node


class LinkedListTest(TestCase):
    @staticmethod
    def _set_up_empty_linked_list():
        return LinkedList()


    def test_append_on_empty_linked_list(self):
        node = Node(value=4)
        ls = self._set_up_empty_linked_list()
        ls.append(node)
        curr_node = ls.head
        last_node = None
        while True:
            if curr_node.next is None:
                last_node = node
                break
            curr_node = curr_node.next

        self.assertEqual(node.value, last_node.value)



    def test_prepend_on_empty_linked_list(self):
        ...

    def test_insert_after_on_empty_linked_list(self):
        ...

    def test_delete_on_empty_linked_list(self):
        ...

    def test_find_on_empty_linked_list(self):
        ...

    def test_reverse_on_empty_linked_list(self):
        ...

    def test_to_list_on_empty_linked_list(self):
        ...

    def test__len__on_empty_list(self):
        ...