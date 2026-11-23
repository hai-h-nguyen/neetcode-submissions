class Solution:
    def minWindow(self, s: str, t: str) -> str:
        tCounter = Counter(t)
        have, need = 0, len(tCounter)  # Change here to use len(tCounter)
        window = {}
        left = 0
        ans = [-1, -1]
        minLen = float('inf')  # Use inf to simplify min length comparison

        for right in range(len(s)):
            window[s[right]] = window.get(s[right], 0) + 1
            
            if s[right] in tCounter and window[s[right]] == tCounter[s[right]]:
                have += 1
            
            while have == need:
                # Update answer if the current window is smaller
                if right - left + 1 < minLen:
                    ans = [left, right]
                    minLen = right - left + 1
                
                # Now try to shrink the window from the left
                if s[left] in tCounter:
                    if window[s[left]] == tCounter[s[left]]:
                        have -= 1  # Only decrease have if we drop below the required count
                window[s[left]] -= 1
                left += 1
        
        l, r = ans
        # Return the result if a valid window was found
        return s[l:r+1] if minLen != float('inf') else ""