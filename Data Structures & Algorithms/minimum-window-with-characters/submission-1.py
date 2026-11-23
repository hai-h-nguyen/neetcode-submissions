class Solution:
    def minWindow(self, s: str, t: str) -> str:
        target = Counter(t)
        curr = {}

        have, need = 0, len(target)
        ans = [-1, -1]
        minLen = float('inf')
        l = 0

        for r in range(len(s)):
            
            curr[s[r]] = curr.get(s[r], 0) + 1
            if s[r] in target and curr[s[r]] == target[s[r]]:
                have += 1
            
            while have == need:
                if r - l + 1 < minLen:
                    minLen = r - l + 1
                    ans = [l, r]

                # recalculate have
                if s[l] in target and curr[s[l]] == target[s[l]]:
                    have -= 1

                curr[s[l]] -= 1
                

                
                l += 1
        l, r = ans
        return s[l:r+1]

