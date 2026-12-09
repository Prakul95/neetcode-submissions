class ListNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):

        self.first = ListNode(-1,-1)
        self.last = ListNode(-1,-1)
        self.capacity = capacity
        self.size = 0
        self.dict_map = {}

        self.first.next = self.last
        self.last.prev = self.first
    
    def insert(self, node):

        prev = self.first
        next = prev.next


        prev.next = node
        next.prev = node
        node.next = next
        node.prev = prev
        


        return
        
    def delete(self, node):

        next = node.next
        prev = node.prev

        next.prev = prev
        prev.next = next

        return 

    def get(self, key: int) -> int:

        if key in self.dict_map:
            self.delete(self.dict_map[key])
            self.insert(self.dict_map[key])
            return self.dict_map[key].value
        return -1
        

    def put(self, key: int, value: int) -> None:

        if key in self.dict_map:
            self.delete(self.dict_map[key])
            self.insert(self.dict_map[key])
            self.dict_map[key].value = value
            return 
        
        new_node = ListNode(key, value)
        if self.size>=self.capacity:
            lru = self.last.prev
            self.delete(lru)
            del self.dict_map[lru.key]
            self.size-=1
        self.size+=1
        self.dict_map[new_node.key] = new_node
        self.insert(new_node)

        return 


        
