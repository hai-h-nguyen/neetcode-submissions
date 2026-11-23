class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
         
        ROWS, COLS = len(board), len(board[0])
        visit = set()

        def dfs(r, c, curr_len):
            if curr_len == len(word):
                return True

            if r not in range(ROWS):
                return False
            
            if c not in range(COLS):
                return False

            if (r, c) in visit:
                return False
            
            if board[r][c] != word[curr_len]:
                return False

            ret = False
            visit.add((r, c))
            if (dfs(r+1, c, curr_len+1) or
                dfs(r, c+1, curr_len+1) or
                dfs(r-1, c, curr_len+1) or
                dfs(r, c-1, curr_len+1)):
                ret = True
            visit.remove((r, c))
            return ret
        
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == word[0] and (r, c) not in visit:
                    if dfs(r, c, 0):
                        return True
        
        return False
