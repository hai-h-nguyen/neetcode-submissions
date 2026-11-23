class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        ans = []
        curr_sol = []
        candidates.sort()
        def choose(i, curr_target):
            if curr_target == 0:
                ans.append(curr_sol.copy())
                return
            
            if i >= len(candidates) or curr_target < 0:
                return
            
            curr_sol.append(candidates[i])
            choose(i+1, curr_target - candidates[i])

            curr_sol.pop()
            while i + 1 < len(candidates) and candidates[i] == candidates[i+1]:
                i += 1
            choose(i+1, curr_target)
        
        choose(0, target)
        return ans