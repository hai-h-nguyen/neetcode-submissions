class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        ROWS, COLS = len(board), len(board[0])
        visit = set()
        def dfs(r, c, i):
            if i == len(word):
                return True

            if r not in range(ROWS) or c not in range(COLS):
                return False
            
            if (r, c) in visit:
                return False

            # this is at the end to make sure r, c are within range (checks above)
            if board[r][c] != word[i]:
                return False 

            visit.add((r, c))
            ret =   (dfs(r+1, c, i+1) or
                    dfs(r-1, c, i+1) or
                    dfs(r, c-1, i+1) or
                    dfs(r, c+1, i+1))
            visit.remove((r, c))
            return ret
        
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == word[0] and (r, c) not in visit:
                    if dfs(r, c, 0):
                        return True
        return False