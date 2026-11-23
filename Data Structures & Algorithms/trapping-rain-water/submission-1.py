class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height)-1

        res = 0
        minLeft, minRight = height[l], height[r]

        while l < r:
            if minLeft < minRight:
                l += 1
                minLeft = max(minLeft, height[l])
                res += minLeft - height[l]
            else:
                r -= 1
                minRight = max(minRight, height[r])
                res += minRight - height[r]
        return res