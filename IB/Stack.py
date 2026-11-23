class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


class Stack:
    def __init__(self, head=None):
        self.head = head
    
    def push(self, val):
        if self.head is None:
            self.head = Node(val)
        else:
            n = Node(val, self.head)
            self.head = n

    def pop(self):
        if self.head is None:
            raise IndexError("Pop from empty stack")
        value = self.head.val
        self.head = self.head.next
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
            return "Empty Stack"
        return " -> ".join(str(val) for val in self)

# stack = Stack()
# [stack.push(i**2) for i in range(10)]

# print(stack)

# print(stack.pop())
# stack.push(1000)

# print(stack)

# for item in stack:
#     print(stack.pop())