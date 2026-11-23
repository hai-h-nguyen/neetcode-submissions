import bisect
class TimeMap:

    def __init__(self):
        self.dict = {}
        self.timestamps = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        combined_key = (key, timestamp)
        self.dict[combined_key] = value
        if key in self.timestamps:
            self.timestamps[key].append(timestamp)
        else:
            self.timestamps[key] = [timestamp]
        

    def get(self, key: str, timestamp: int) -> str:
        combined_key = (key, timestamp)
        if combined_key in self.dict:
            return self.dict[combined_key]
        else:
            if key in self.timestamps:
                all_times = self.timestamps[key]
                # search requested timestamp
                search_idx = bisect.bisect_left(all_times, timestamp)
                if search_idx == 0:
                    return ""

                new_key = (key, all_times[search_idx-1])
                return self.dict[new_key]
        return ""
        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)