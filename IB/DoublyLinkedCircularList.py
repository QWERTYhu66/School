class Node:
    def __init__(self, data):
        self.data = data
        self.prev = self
        self.next = self

class DoublyLinkedCircularList:
    def __init__(self, node=None):
        self.node = node

    def isEmpty(self):
        return self.node is None


DoublyLinkedCircularList(Node(0xb9))
DoublyLinkedCircularList(Node(0x45))
DoublyLinkedCircularList(Node("Seb"))