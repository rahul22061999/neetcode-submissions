class Node:
    def __init__(self, key, val):
        self.key = key 
        self.val = val 
        self.next = None 
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.cap = capacity

        self.mru, self.lru = Node(0,0),Node(0,0)

        # initialize mru and lru Nodes
        self.mru.next = self.lru
        self.lru.prev = self.mru

    def remove(self, node):
        prev_node = node.prev
        next_node = node.next

        prev_node.next = next_node
        next_node.prev = prev_node
    
    def insert(self, node):
        prev_node = self.mru
        next_node = self.mru.next

        prev_node.next = node
        next_node.prev = node

        node.next = next_node
        node.prev = prev_node
        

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

        if len(self.cache) > self.cap:
            node = self.lru.prev

            self.remove(node)
            del self.cache[node.key]



        
