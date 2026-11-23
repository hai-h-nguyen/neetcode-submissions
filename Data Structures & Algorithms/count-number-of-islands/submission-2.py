class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visit = set()

        ROWS, COLS = len(grid), len(grid[0])
        
        def dfs(r, c):
            if r not in range(ROWS) or c not in range(COLS):
                return
            
            if grid[r][c] == "0":
                return
            
            if (r, c) in visit:
                return
            
            visit.add((r, c))
            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)
        
        ans = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r, c) not in visit:
                    ans += 1
                    dfs(r, c)
        
        return ans