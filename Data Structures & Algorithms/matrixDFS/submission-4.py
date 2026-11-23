class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        res = 0
        ROWS, COLS = len(grid), len(grid[0])
        visit = set()

        def dfs(r, c):
            nonlocal res
            if r not in range(ROWS) or c not in range(COLS):
                return
            
            if (r, c) in visit:
                return
             
            if grid[r][c] == 1:
                return
            
            if r == ROWS - 1 and c == COLS - 1:
                res += 1
                return
            
            visit.add((r, c))
            
            dfs(r+1, c)
            dfs(r, c+1)
            dfs(r-1, c)
            dfs(r, c-1)

            visit.remove((r, c))
        
        dfs(0, 0)
        return res
