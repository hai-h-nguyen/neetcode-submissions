class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        memo = {}

        def dp(i: int) -> int:
            # cost to reach stair [i]
            # answer: dp(n)
            # opt 1: pay the cost at [i-1] and step 1 floor

            # opt 2: pay the cost at [i-2] and step 2 floors
            if i <= 1:
                return 0
            if i in memo:
                return memo[i]
            else:
                memo[i] = min(cost[i-1] + dp(i-1), cost[i-2] + dp(i-2))
            return memo[i]
        
        return dp(len(cost))