class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROWS, COLS = len(matrix), len(matrix[0])
        # mask = [[0] * COLS for _ in range(ROWS)]

        # for r in range(ROWS):
        #     for c in range(COLS):
        #         if matrix[r][c] == 0 and mask[r][c] == 0:
        #             for c_ in range(COLS):
        #                 if matrix[r][c_] != 0:
        #                     matrix[r][c_] = 0
        #                     mask[r][c_] = 1
        #             for r_ in range(ROWS):
        #                 if matrix[r_][c] != 0:
        #                     matrix[r_][c] = 0
        #                     mask[r_][c] = 1

        zero_rows = []
        zero_cols = []
        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0:
                    if r not in zero_rows:
                        zero_rows.append(r)
                    if c not in zero_cols:
                        zero_cols.append(c)
        
        print(zero_rows, zero_cols)
        for r in zero_rows:
            for c in range(COLS):
                matrix[r][c] = 0 

        for c in zero_cols:
            for r in range(ROWS):
                matrix[r][c] = 0 