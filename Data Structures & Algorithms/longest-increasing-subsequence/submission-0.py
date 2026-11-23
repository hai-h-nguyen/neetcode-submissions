class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        
        def dp(i):
            if i == 0:
                return 1
            
            ans = 1
            for j in range(i-1, -1, -1):
                if nums[i] > nums[j]:
                    ans = max(ans, dp(j) + 1)
            
            return ans
        
        ans = 1
        for i in range(len(nums)):
            ans = max(ans, dp(i))
        return ans