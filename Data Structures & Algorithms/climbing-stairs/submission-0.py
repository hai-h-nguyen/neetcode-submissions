class Solution:
    def climbStairs(self, n: int) -> int:
        
        ans = 0
        def dp(i):
            # the number of ways to climb when there are i # of steps to reach
            # top

            if i == 0:
                return 0
            
            if i == 1:
                return 1
            
            if i == 2:
                return 2
            
            return dp(i-1) + dp(i-2)
        
        return dp(n)