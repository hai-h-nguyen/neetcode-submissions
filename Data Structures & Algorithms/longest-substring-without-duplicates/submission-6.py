class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        length = len(s)
        L = 0
        window = {}
        maxLen = 0

        for R in range(length):
            if s[R] in window:
                maxLen = max(len(window) + 1, maxLen)

                # Increase left pointer until there is no duplicate character
                last_s_R = window[s[R]]
                L = last_s_R + 1
                window = {}
                for i in range(L, R):
                    window[s[i]] = i

            window[s[R]] = R
            print(window)
        
        return max(maxLen - 1, len(window))