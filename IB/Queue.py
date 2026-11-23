class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

class Queue:
    def __init__(self):
       self.head = None
       self.tail = None

    def enqueue(self, val):
        node = Node(val)
        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def dequeue(self):
        if self.head is None:
            raise IndexError("Dequeue from empty queue")
        value = self.head.val
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        return value

    def isEmpty(self):
        return self.head is None

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.val
            current = current.next

    def __str__(self):
        if self.head is None:
            return "Empty Queue"
        return " -> ".join(str(val) for val in self)

# queue = Queue()
# [queue.enqueue(i**2) for i in range(10)]

# print(queue)

# print(queue.dequeue())
# queue.enqueue(1000)

# print(queue)

# for item in queue:
#     print(queue.dequeue())