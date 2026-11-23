class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        ans = []
        n = len(nums)
        curr_sol = []
        def choose(i):
            if i == n:
                ans.append(curr_sol.copy())
                return
            
            # choose nums[i] in the subset
            curr_sol.append(nums[i])
            choose(i+1)

            # skip nums[i]
            curr_sol.pop()
            choose(i+1)
        
        choose(0)
        return ans