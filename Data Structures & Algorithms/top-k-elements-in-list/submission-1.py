class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)

        heap = []
        for val, freq in counter.items():
            heapq.heappush(heap, [-freq, val])
        
        res = []
        for _ in range(k):
            _, val = heapq.heappop(heap)
            res.append(val)
        return res
