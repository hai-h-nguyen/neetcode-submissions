class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        ans = set()
        ans_lst = []

        curr_sol = []

        def back_track(curr_target):
            if curr_target == 0:
                sol = tuple(sorted(curr_sol).copy())
                if sol not in ans:
                    ans_lst.append(list(sol))
                ans.add(sol)
                return
            if curr_target < 0:
                return
            
            for num in nums:
                curr_sol.append(num)
                back_track(curr_target - num)
                curr_sol.pop()
        
        back_track(target)
        return ans_lst