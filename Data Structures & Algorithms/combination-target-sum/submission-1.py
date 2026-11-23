class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        res = []
        candidate = []
        def dfs(curr_target):
            if curr_target == target:
                cand = sorted(candidate.copy())
                if cand not in res:
                    res.append(cand)
                return
            
            if curr_target > target:
                return
            
            for num in nums:
                candidate.append(num)
                dfs(curr_target + num)
                candidate.remove(num)
        
        dfs(0)
        return res
