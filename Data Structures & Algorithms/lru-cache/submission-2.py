class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None 
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.mru = Node(0,0)
        self.lru = Node(0,0)

        # connect mru with lru
        self.mru.next = self.lru
        self.lru.prev = self.mru
    
    def remove(self, node):
        prev = node.prev
        nxt = node.next

        prev.next = nxt 
        nxt.prev = prev

    def insert(self, node):
        prev = self.mru
        nxt = self.mru.next 

        prev.next = node
        nxt.prev = node 

        node.prev = prev 
        node.next = nxt
        

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])

        
        node = Node(key, value)
        self.cache[key] = node 
        self.insert(self.cache[key])

        if len(self.cache) > self.capacity:
            node = self.lru.prev

            self.remove(node)
            del self.cache[node.key]


        
