class CountSquares:

    def __init__(self):
        self.dict = Counter()
        

    def add(self, point: List[int]) -> None:
        self.dict[tuple(point)] += 1
        

    def count(self, point: List[int]) -> int:
        px, py = point
        res = 0

        for curr_point, curr_freq in self.dict.items():
            cx, cy = curr_point
        
            if abs(px - cx) != abs(py - cy) or cx == px or cy == py:
                continue
            
            res += self.dict[(cx, py)]*self.dict[(px, cy)]*curr_freq
        
        return res
