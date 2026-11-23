class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ROWS, COLS = len(board), len(board[0])

        visit = set()
        for r in range(ROWS):
            visit = set()
            for c in range(COLS):
                if board[r][c] != '.':
                    if board[r][c] in visit:
                        return False
                    else:
                        visit.add(board[r][c])

        for c in range(COLS):
            visit = set()
            for r in range(ROWS):
                if board[r][c] != '.':
                    if board[r][c] in visit:
                        return False
                    else:
                        visit.add(board[r][c])

        visit = defaultdict(set)
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] != '.':
                    if board[r][c] in visit[(r//3, c//3)]:
                        return False
                    else:
                        visit[(r//3, c//3)].add(board[r][c])

        return True