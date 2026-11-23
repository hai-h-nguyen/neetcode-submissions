class Solution:
    # def climbStairs(self, n: int) -> int:
        
    #     memo = {}
    #     # TC: O(n)
    #     # SC: O(n)
    #     def dp(i):
    #         # the number of distinct way to climb to a staircase of i step
    #         if i == 1:
    #             return 1
    #         if i == 2:
    #             return 2
            
    #         if i in memo:
    #             return memo[i]
            
    #         temp = dp(i-1) + dp(i-2)
    #         memo[i] = temp
    #         return temp

    #     return dp(n)

# Bottom-up

    def climbStairs(self, n: int) -> int:
        dp_1 = 1
        dp_2 = 1

        dp = 0
        for i in range(n-1):
            dp = dp_1 + dp_2
            dp_2 = dp_1
            dp_1 = dp
        return dp_1