class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visit = set()

        def dfs(r, c):
            if r not in range(ROWS) or c not in range(COLS):
                return 0
            
            if (r, c) in visit:
                return 0
            
            if grid[r][c] == 1:
                return 0

            if r == ROWS - 1 and c == COLS - 1:
                return 1

            res = 0
            visit.add((r, c))
            res += dfs(r + 1, c)
            res += dfs(r - 1, c)
            res += dfs(r, c + 1)
            res += dfs(r, c - 1)
            visit.remove((r, c))
            return res
        
        return dfs(0, 0)