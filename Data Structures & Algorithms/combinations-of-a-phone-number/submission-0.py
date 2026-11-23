class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        ans = []

        if len(digits) == 0:
            return []
        
        encode = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}

        def choose(i, curr_sol):
            if i == len(digits):
                ans.append(curr_sol)
                return
            
            c = digits[i]

            choices = encode[c]
            for choice in choices:
                choose(i+1, curr_sol + choice)
        
        choose(0, "")
        return ans

