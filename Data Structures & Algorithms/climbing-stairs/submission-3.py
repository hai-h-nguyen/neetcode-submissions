class Solution:
    def climbStairs(self, n: int) -> int:
        
        memo = {}
        def dp(i):
            # the number of distinct way to climb to a staircase of i step
            if i == 1:
                return 1
            if i == 2:
                return 2
            
            if i in memo:
                return memo[i]
            
            temp = dp(i-1) + dp(i-2)
            memo[i] = temp
            return temp

        return dp(n)