class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        digits = digits[::-1]

        ans = []
        carry = 0
        for i, digit in enumerate(digits):
            if i == 0:
                if digit == 9:
                    carry = 1
                    ans.append(0)
                else:
                    carry = 0
                    ans.append(digit + 1)
            else:
                temp = digit + carry
                if temp == 10:
                    carry = 1
                    ans.append(0)
                else:
                    carry = 0
                    ans.append(temp)
        if carry == 1:
            ans.append(carry)
        return ans[::-1]
