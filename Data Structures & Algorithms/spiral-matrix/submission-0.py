class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        ROWS, COLS = len(matrix), len(matrix[0])

        top, bottom = 0, ROWS - 1
        left, right = 0, COLS - 1
        res = []
        while left <= right and top <= bottom:
            for c in range(left, right + 1):
                res.append(matrix[top][c])
            top += 1

            for r in range(top, bottom + 1):
                res.append(matrix[r][right])
            right -= 1

            if not (left <= right and top <= bottom):
                break

            for c in range(right, left-1, -1):
                res.append(matrix[bottom][c])
            bottom -= 1

            for r in range(bottom, top-1, -1):
                res.append(matrix[r][left])
            left += 1
        
        return res