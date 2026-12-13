class LRUCache:

    def __init__(self, capacity: int):
        self.od = OrderedDict()
        self.size = 0
        self.capacity = capacity

    def get(self, key: int) -> int:
        if key in self.od:
            self.od.move_to_end(key)
            return self.od[key]
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.od:
            self.od[key] = value
            self.od.move_to_end(key, last=True)
        else:
            self.od[key] = value
            self.size +=1
        while self.size > self.capacity:
            self.od.popitem(last=False)
            self.size -= 1