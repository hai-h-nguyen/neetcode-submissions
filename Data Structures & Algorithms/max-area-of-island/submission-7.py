class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        visit = set()

        def dfs(r, c):
            if r not in range(ROWS) or c not in range(COLS):
                return
            
            if grid[r][c] == 0:
                return
            
            if (r, c) in visit:
                return
            
            visit.add((r, c))
            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)
        
        max_area = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1 and (r, c) not in visit:
                    dfs(r, c)
                    max_area = max(len(visit), max_area)
                    visit = set()
        
        return max_area