class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        
        ROWS, COLS = len(grid), len(grid[0])

        queue = deque()
        queue.append((0, 0))

        moves = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        min_len = math.inf
        visit = set()
        visit.add((0, 0))
        curr_len = 0

        while queue:
            n = len(queue)
            for _ in range(n):
                r, c = queue.popleft()

                if r == ROWS - 1 and c == COLS - 1:
                    return curr_len
            
                for (dr, dc) in moves:
                    if r + dr not in range(ROWS) or \
                       c + dc not in range(COLS) or \
                       grid[r+dr][c+dc] == 1 or \
                       (r+dr, c+dc) in visit:
                        continue
                    
                    queue.append((r+dr, c+dc))
                    visit.add((r+dr, c+dc))
            curr_len += 1
        return -1