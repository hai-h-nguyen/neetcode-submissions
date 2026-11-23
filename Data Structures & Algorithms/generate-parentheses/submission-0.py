class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        if n == 1:
            return ["()"]
        
        ans = []
        pairs = self.generateParenthesis(n-1)
        for pair in pairs:
            length = len(pair)
            for i in range(length):
                candidate = pair[:i] + "()" + pair[i:]
                if candidate not in ans:
                    ans.append(candidate)
        return ans
    