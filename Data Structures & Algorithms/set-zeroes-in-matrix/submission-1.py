class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROWS, COLS = len(matrix), len(matrix[0])
        mask = [[0] * COLS for _ in range(ROWS)]

        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0 and mask[r][c] == 0:
                    for c_ in range(COLS):
                        if matrix[r][c_] != 0:
                            matrix[r][c_] = 0
                            mask[r][c_] = 1
                    for r_ in range(ROWS):
                        if matrix[r_][c] != 0:
                            matrix[r_][c] = 0
                            mask[r_][c] = 1
                # print(matrix)
                # print(mask)
                # print("-------")
# 0, 1, 2, 0
# 3, 4, 5, 2
# 1, 3, 1, 5