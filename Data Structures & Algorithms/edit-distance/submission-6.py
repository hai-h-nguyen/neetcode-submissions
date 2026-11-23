class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        memo = {}

        def dp(i1, i2):
            if i1 == -1:
                return i2
            
            if i2 == -1:
                return i1
            
            if (i1, i2) in memo:
                return memo[(i1,i2)]

            # abce dbe: abc db
            print(i1, i2)
            if word1[i1] == word2[i2]:
                memo[(i1, i2)] = dp(i1-1, i2-1)
                return dp(i1-1, i2-1)
            else:
                # replace
                # abcd ace: replace "d" with "e" --> abc, ac
                replace = dp(i1-1, i2-1) + 1

                # delete
                # abcd ace: delete "d" or "e": dp(i1-1, i2), dp(i1, i2-1)
                delete = min(dp(i1-1, i2) + 1, dp(i1, i2-1) + 1)

                memo[(i1, i2)] = min(replace, delete)

                return min(replace, delete)
        
        return dp(m-1, n-1) + 1