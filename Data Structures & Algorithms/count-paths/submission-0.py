class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        moves = [[0, 1], [1, 0]]
        memo = {}

        def dp(i, j):
            # the number of unique paths from (i, j) to (m-1, n-1)
            if i == m-1 and j == n-1:
                return 1
            
            if i not in range(m) or j not in range(n):
                return 0
            
            if (i, j) in memo:
                return memo[(i, j)]
            
            memo[(i, j)] = dp(i+1, j) + dp(i, j+1)
            return memo[(i, j)]
        
        return dp(0, 0)