class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cnt = Counter(nums)

        sorted_keys = sorted(cnt, key=cnt.get, reverse=True)

        return sorted_keys[:k]