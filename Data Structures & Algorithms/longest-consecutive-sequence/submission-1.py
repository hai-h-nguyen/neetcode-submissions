class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        my_set = set(nums)
        max_len = -1

        for num in nums:

            if num - 1 not in my_set:
                start = num
                curr_len = 1

                while start + 1 in nums:
                    curr_len += 1
                    start += 1
                
                max_len = max(max_len, curr_len)
        
        return max_len