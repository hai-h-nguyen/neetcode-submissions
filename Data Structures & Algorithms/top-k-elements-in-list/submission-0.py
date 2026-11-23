class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = Counter(nums)

        max_heap = []

        for num, freq in freq_dict.items():
            heapq.heappush(max_heap, (-freq, num))
        
        ret = []
        for _ in range(k):
            ret.append(heapq.heappop(max_heap)[1])
        
        return ret