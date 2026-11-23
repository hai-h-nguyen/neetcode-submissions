class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        ans = []

        curr_sol = []

        def choose(i):
            if i >= len(nums):
                print(tuple(curr_sol))
                if sorted(curr_sol.copy()) not in ans:
                    ans.append(sorted(curr_sol.copy()))
                return
            
            curr_sol.append(nums[i])
            choose(i+1)

            curr_sol.pop()
            choose(i+1)
        
        choose(0)
        return list(ans)