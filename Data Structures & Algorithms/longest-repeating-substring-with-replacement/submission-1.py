class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freqd = {}
        maxf = 0

        L = 0
        for R in range(len(s)):
            freqd[s[R]] = freqd.get(s[R], 0) + 1
            maxf = max(maxf, freqd[s[R]])

            while R - L + 1 - maxf > k:
                freqd[s[L]] -= 1
                L += 1
        
        return R - L + 1