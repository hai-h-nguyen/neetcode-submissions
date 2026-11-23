class Solution:
    def myPow(self, x: float, n: int) -> float:
        
        def dp(i):
            if i == 0:
                return 1
            
            if i == 1:
                return x
            
            if i % 2 == 0:
                return dp(i//2)*dp(i//2)
            else:
                return x*dp((i-1)//2)*dp((i-1)//2)
        if n > 0:
            return dp(n)
        else:
            return 1/dp(-n)