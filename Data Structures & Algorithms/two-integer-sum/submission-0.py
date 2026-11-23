class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        my_dict = {}
        ret = None

        for i, num in enumerate(nums):
            if target - num in my_dict:
                ret = [my_dict[target-num], i]
            
            my_dict[num] = i
        
        return ret