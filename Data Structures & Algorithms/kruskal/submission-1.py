
class UnionFind:
    def __init__(self, n):
        self.par = {}
        self.rank = {}

        for i in range(n):
            self.par[i] = i
            self.rank[i] = 0
    
    def find(self, i):
        if self.par[i] != i:
            self.par[i] = self.find(self.par[i])
        return self.par[i]
    
    def union(self, n1, n2):
        p1, p2 = self.find(n1), self.find(n2)

        if p1 == p2:
            return False
        else:
            if self.rank[p1] > self.rank[p2]:
                self.par[p2] = p1
            elif self.rank[p1] < self.rank[p2]:
                self.par[p1] = p2
            else:
                self.par[p1] = p2
                self.rank[p2] += 1
        return True


class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        minHeap = []
        res = 0
        unionfind = UnionFind(n)
        n_components = 0

        for src, dst, w in edges:
            heapq.heappush(minHeap, [w, src, dst])
        
        while n_components < n and minHeap:
            weight, src, dst = heapq.heappop(minHeap)
            if unionfind.union(src, dst):
                res += weight
                n_components += 1

        return res if n_components == n-1 else -1