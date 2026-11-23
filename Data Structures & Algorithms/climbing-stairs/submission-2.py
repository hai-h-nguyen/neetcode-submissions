class Solution:
    def climbStairs(self, n: int) -> int:

        memo = {}

        
        def dp(i : int) -> int:
            if i == 1:
                return 1
            if i == 2:
                return 2

            if i in memo:
                return memo[i]
            

            memo[i] = dp(i-1) + dp(i-2)
            return memo[i]
        
        return dp(n)

    # n = 3
    # dp(1) = 1
    # dp(2) = 2
    # dp(3) = dp(2)