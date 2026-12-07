class Node:
    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value
        self.previous: Node = None
        self.next: Node = None

class LinkedList:
    def __init__(self):
        self.head = Node(-1, -1)
        self.tail = Node(-1, -1)
        self.head.next = self.tail
        self.tail.previous = self.head

    def unlink(self, node: Node):
        prev = node.previous
        next = node.next
        prev.next = next
        next.previous = prev

    def push(self, node: Node):
        first = self.head.next
        self.head.next = node
        node.next = first
        first.previous = node
        node.previous = self.head

    def pop(self) -> Node:
        node = self.tail.previous
        self.unlink(node)
        return node

    def moveToTop(self, node):
        self.unlink(node)
        self.push(node)

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.ll = LinkedList()
        self.elements = {}

    def get(self, key: int) -> int:
        node = self.elements.get(key, None)
        if not node:
            return -1
        self.ll.moveToTop(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.elements:
            node = self.elements[key]
            node.value = value
            self.ll.moveToTop(node)
        elif len(self.elements) == self.capacity:
            # pop last item
            node = self.ll.pop()
            self.elements.pop(node.key)
            # add new item
            node = Node(key, value)
            self.ll.push(node)
            self.elements[key] = node
        else:
            # just add a new item
            node = Node(key, value)
            self.ll.push(node)
            self.elements[key] = node
        
