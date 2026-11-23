class LRUCache:

    def __init__(self, capacity: int):
        self.dict = {}
        self.capacity = capacity
        self.times = {}
        self.step = 0

    def get(self, key: int) -> int:
        self.step += 1
        if key in self.dict:
            self.times[key] = self.step
            return self.dict[key]        
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        self.step += 1
        self.dict[key] = value
        self.times[key] = self.step

        if len(self.dict) > self.capacity:
            min_time = math.inf
            lru_key = None
            for key_, time_ in self.times.items():
                if time_ < min_time:
                    min_time = time_
                    lru_key = key_
            del self.dict[lru_key]
            del self.times[lru_key]
        
