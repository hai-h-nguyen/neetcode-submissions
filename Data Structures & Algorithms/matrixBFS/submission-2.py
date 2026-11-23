class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        queue = deque([(0, 0)])
        visited = set()

        curr_len = 0

        moves = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        while queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()

                if r == ROWS - 1 and c == COLS - 1:
                    return curr_len


                for move in moves:
                    dr, dc = move
                    new_r, new_c = r+dr, c+dc
                    if new_r not in range(ROWS):
                        continue
                    
                    if new_c not in range(COLS):
                        continue
                    
                    if (new_r, new_c) in visited:
                        continue
                    
                    if grid[new_r][new_c] == 1:
                        continue
                    
                    visited.add((new_r, new_c))
                    queue.append((new_r, new_c))
            curr_len += 1
        
        return -1