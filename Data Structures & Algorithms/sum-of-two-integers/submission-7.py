class Solution:
    def getSum(self, a: int, b: int) -> int:
        shortener = 0xffffffff

        while (b & shortener > 0):
            carry = (a & b) << 1
            a = a ^ b
            b = carry

        return a & shortener if b > 0 else a