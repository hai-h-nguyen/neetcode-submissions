import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        def computeTime(k: int) -> int:
            ans = 0
            for pile in piles:
                ans += math.ceil(pile / k)
            return ans
        
        left, right = 1, max(piles)
        while left <= right:
            mid = (left + right) // 2
            time = computeTime(mid)
            if time > h:
                left = mid + 1
            elif time <= h:
                res = mid
                right = mid - 1
        
        return res
