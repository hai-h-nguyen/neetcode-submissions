class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visit = set()
        max_area = 0
        ROWS, COLS = len(grid), len(grid[0])

        def dfs(r, c):
            if r not in range(ROWS) or \
               c not in range(COLS) or \
               grid[r][c] == 0 or \
               (r, c) in visit:
               return 0
            
            visit.add((r, c))
            moves = [[1, 0], [-1, 0], [0, 1], [0, -1]]

            area = 1
            for move in moves:
                dr, dc = move
                area += dfs(r + dr, c + dc)
            
            return area

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1 and (r, c) not in visit:
                    max_area = max(max_area, dfs(r, c))
        
        return max_area
