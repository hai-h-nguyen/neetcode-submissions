class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        ans = []
        curr_subset = []
        def dfs(i: int) -> None:
            if i >= len(nums):
                ans.append(curr_subset.copy())
                return
        
            curr_subset.append(nums[i])
            dfs(i+1)

            curr_subset.pop()
            dfs(i+1)
        
        dfs(0)
        return ans
