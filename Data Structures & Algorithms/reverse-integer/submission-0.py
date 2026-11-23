class Solution:
    def reverse(self, x: int) -> int:
        x_remaining = abs(x)

        result = 0
        while x_remaining:
            result = result*10 + x_remaining % 10
            x_remaining //= 10
        result =  -result if x < 0 else result
        MIN = -2**31
        MAX = 2**31-1
        if result < MIN or result > MAX:
            result = 0
        return result