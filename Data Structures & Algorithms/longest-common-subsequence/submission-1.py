class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        memo = {}

        def dp(i1, i2):
            if i1 == m or i2 == n:
                return 0
            
            if (i1, i2) in memo:
                return memo[(i1, i2)]

            if text1[i1] == text2[i2]:
                memo[(i1, i2)] = dp(i1+1, i2+1) + 1
                return dp(i1+1, i2+1) + 1
            else:
                memo[(i1, i2)] = max(dp(i1+1, i2), dp(i1, i2+1))
                return max(dp(i1+1, i2), dp(i1, i2+1))
        
        return dp(0, 0)