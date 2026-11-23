class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        record = {}

        for i, num in enumerate(nums):
            if target - num in record.values():
                for j, pre in enumerate(nums[:i]):
                    if pre == target - num:
                        return [j, i]
            else:
                record[i] = num
