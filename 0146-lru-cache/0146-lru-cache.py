class LRUCache(object):

    def __init__(self, capacity):
        """
        :type capacity: int
        """
        self.cache = {}
        self.capacity = capacity
        self.cnt = 0
    def get(self, key):
        """
        :type key: int
        :rtype: int
        """
        self.cnt += 1 
        if self.cache.get(key) is None:
            return -1
        
        val, _ = self.cache[key]
        self.cache[key] = (val, self.cnt)

        return val

    def put(self, key, value):
        """
        :type key: int
        :type value: int
        :rtype: None
        """
        self.cnt += 1
        if self.cache.get(key) is not None:
            self.cache[key] = (value, self.cnt)
            return

        if len(self.cache.keys()) >= self.capacity:
            keys = list(self.cache.keys())
            lru_val = 3e5
            lru_key = -1

            for k in keys:
                _, cycle = self.cache[k]
                if cycle < lru_val:
                    lru_val = cycle
                    lru_key = k
            
            del self.cache[lru_key]

        self.cache[key] = (value, self.cnt)
        return

        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)