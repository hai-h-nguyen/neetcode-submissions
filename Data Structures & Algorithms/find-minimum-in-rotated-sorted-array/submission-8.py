class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1

        if nums[-1] >= nums[0]:
            return nums[0]

        while l < r:
            mid = l + (r - l) // 2

            # right has the min
            if nums[l] < nums[mid]:
                l = mid
            # left has the min
            else:
                r = mid

        return nums[l+1]