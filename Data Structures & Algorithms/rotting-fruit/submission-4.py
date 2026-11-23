class Solution:
    # TC: O(m*n)
    # SC: O(m*n)
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        fresh = 0
        queue = deque()

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    queue.append((r, c))
        
        moves = [[0, 1], [0, -1], [-1, 0], [1, 0]]
        minutes = 0
        while queue and fresh:
            for _ in range(len(queue)):
                r, c = queue.popleft()

                for dr, dc in moves:
                    new_r, new_c = r + dr, c + dc
                    if new_r in range(ROWS) and new_c in range(COLS) and grid[new_r][new_c] == 1:
                        grid[new_r][new_c] = 2
                        queue.append((new_r, new_c))
                        fresh -= 1
            minutes += 1
        
        if fresh == 0:
            return minutes
        else:
            return -1