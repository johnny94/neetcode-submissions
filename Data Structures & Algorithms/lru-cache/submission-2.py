class LRUCache:
    class Node:
        def __init__(self, key, val):
            self.key = key
            self.val = val
            self.prev = None
            self.next = None

    class DoubleLinkedList:
        def __init__(self):
            self.head = LRUCache.Node(0, 0)
            self.tail = LRUCache.Node(0, 0)
            self.head.next = self.tail
            self.tail.prev = self.head
            self.size = 0
        
        def addLast(self, node):
            node.prev = self.tail.prev
            node.next = self.tail
            self.tail.prev.next = node
            self.tail.prev = node

            self.size += 1
        
        def remove(self, node):
            node.next.prev = node.prev
            node.prev.next = node.next

            self.size -= 1

            return node
        
        def removeFirst(self):
            if self.head.next == self.tail:
                return None
            
            first = self.head.next
            self.remove(first)
        
            return first

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = self.DoubleLinkedList()
        self.map = {}
    
    def makeRecently(self, key):
        node = self.map[key]

        self.cache.remove(node)
        self.cache.addLast(node)
    
    def addRecently(self, key, val):
        node = self.Node(key, val)

        self.cache.addLast(node)
        self.map[key] = node 
    
    def deleteKey(self, key):
        node = self.map[key]

        self.cache.remove(node)
        del self.map[key]
    
    def removeLeastRecently(self):
        node = self.cache.removeFirst()
        del self.map[node.key]

    def get(self, key: int) -> int:
        if key not in self.map:
            return -1
        
        self.makeRecently(key)
        return self.map[key].val

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            self.deleteKey(key)
            self.addRecently(key, value)
            return 

        if self.capacity == self.cache.size:
            self.removeLeastRecently()
        
        self.addRecently(key, value)
        
 