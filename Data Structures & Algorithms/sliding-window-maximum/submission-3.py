class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()

        ans = []
        l = 0
        for r, num in enumerate(nums):
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)
            if l > q[0]:
                q.popleft()
            if r >= k - 1:
                ans.append(nums[q[0]])
                l += 1
            
        return ans
            
