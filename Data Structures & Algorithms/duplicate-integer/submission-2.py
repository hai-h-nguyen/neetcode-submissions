class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
         if len(nums) == 0:
            return False
         my_dict = Counter(nums)

         return max(my_dict.values()) > 1