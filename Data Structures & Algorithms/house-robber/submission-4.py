class Solution:
    def rob(self, nums: List[int]) -> int:

        # TC: O(n)
        # SC: O(1)
        if len(nums) <= 2:
            return max(nums)
        
        curr = 0
        prev_2 = nums[0]
        prev_1 = max(nums[0], nums[1])
        n = len(nums)

        for i in range(2, n):
            opt_1 = nums[i] + prev_2
            opt_2 = prev_1
            curr = max(opt_1, opt_2)

            prev_2 = prev_1
            prev_1 = curr
        return curr
        # # top-down DP + memorization        
        # TC: O(n)
        # SC: O(n)
        # memo = {}
        
        # def dp(i):
        #     # the maximum amount of money when robot houses from room 0 - room i
        #     if i == 0:
        #         return nums[0]
            
        #     if i == 1:
        #         return max(nums[0], nums[1])
            
        #     if i in memo:
        #         return memo[i]

        #     # rob house i
        #     opt_1 = dp(i-2) + nums[i]
            
        #     # skip house i
        #     opt_2 = dp(i-1)
        #     memo[i] = max(opt_1, opt_2)
        #     return memo[i]
        
        # return dp(len(nums)-1)