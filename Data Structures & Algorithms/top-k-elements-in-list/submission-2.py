class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_counter = Counter(nums)

        freq_list = [[] for _ in range(len(nums) + 1)]

        for num, freq in freq_counter.items():
            freq_list[freq].append(num)

        res = []
        for freq in range(len(freq_list)-1, -1, -1):
            for num in freq_list[freq]:
                res.append(num)
            
            if len(res) == k:
                break
        
        return res