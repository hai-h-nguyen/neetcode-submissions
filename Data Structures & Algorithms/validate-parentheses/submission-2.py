class Solution:
    def isValid(self, s: str) -> bool:
        pairs_dict = {'[': ']', '(': ')', '{': '}'}

        stack = []

        for char in s:
            stack.append(char)

            if len(stack) > 1 and \
                stack[-2] in pairs_dict and \
                pairs_dict[stack[-2]] == char:
                stack.pop()
                stack.pop()
            
        return len(stack) == 0
