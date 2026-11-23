class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        adj = {}

        for i in range(n):
            adj[i] = []
        
        for s, d, w in edges:
            adj[s].append([d, w])
            adj[d].append([s, w])
        
        visit = set()
        minHeap = []
        mst = []

        for d, w in adj[0]:
            heapq.heappush(minHeap, [w, 0, d])
        visit.add(0)

        while minHeap and len(visit) < n:
            weight, src, dst = heapq.heappop(minHeap)

            if dst in visit:
                continue
            
            mst.append(weight)
            visit.add(dst)

            for node, weight in adj[dst]:
                if node not in visit:
                    heapq.heappush(minHeap, [weight, dst, node])
        
        print(mst)
        return sum(mst) if len(visit) == n else -1


            