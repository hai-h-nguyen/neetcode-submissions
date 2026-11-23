class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        if n == 1:
            return ["()"]
        
        pairs = self.generateParenthesis(n-1)

        res = []
        for pair in pairs:
            for i in range(0, len(pair) + 1):
                candidate = pair[:i] + '()' + pair[i:]
                if candidate not in res:
                    res.append(candidate)
        return res
        