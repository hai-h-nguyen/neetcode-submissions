class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        moves = [[0, 1], [1, 0], [0, -1], [-1, 0]]

        minutes = 0
        fresh = 0

        queue = deque()

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    queue.append((r, c))

            
        while fresh > 0 and queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()

                for (dr, dc) in moves:
                    r_, c_ = r+dr, c+dc
                    if r_ in range(ROWS) and c_ in range(COLS) and \
                        grid[r_][c_] == 1:
                        queue.append((r_, c_))
                        grid[r_][c_] = 2
                        fresh -= 1
            minutes += 1
        
        if fresh == 0:
            return minutes
        return -1