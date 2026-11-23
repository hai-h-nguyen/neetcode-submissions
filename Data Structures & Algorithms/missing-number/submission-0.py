class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        range_nums = len(nums) + 1
        nums += list(range(range_nums))

        ans = 0
        for num in nums:
            ans ^= num
        
        return ans