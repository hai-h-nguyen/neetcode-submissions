class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {'(': ')', '{': '}', '[': ']'}
        
        stack = []

        for c in s:
            if not stack:
                stack.append(c)
            else:
                if stack[-1] in pairs and pairs[stack[-1]] == c:
                    stack.pop()
                else:
                    stack.append(c)
        print(stack)
        return len(stack) == 0