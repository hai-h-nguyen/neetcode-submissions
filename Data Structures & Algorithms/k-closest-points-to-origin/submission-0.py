class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        queue = []

        for (x, y) in points:
            dist = math.sqrt(x**2 + y**2)
            heapq.heappush(queue, (dist, (x, y)))
        
        ans = []
        for _ in range(k):
            ans.append(heapq.heappop(queue)[1])
        
        return ans