class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        current_solution = []
        ret = []

        def choose(i):
            # whether choose nums[i] to be in the solution
            if i == len(nums):
                ret.append(current_solution.copy())
                return
            
            # choose nums[i]
            current_solution.append(nums[i])
            choose(i+1)

            # not
            current_solution.pop()
            choose(i+1)
        
        choose(0)
        return ret