class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = {}

        for i in range(n):
            adj[i] = []
        
        for s, d, w in edges:
            adj[s].append((d, w))
        
        minHeap = [[0, src]]
        shortest = {}

        while minHeap:
            w, node = heapq.heappop(minHeap)

            if node in shortest:
                continue
            
            shortest[node] = w

            for n2, w2 in adj[node]:
                if n2 not in shortest:
                    heapq.heappush(minHeap, [w+w2, n2])
        
        for i in range(n):
            if i not in shortest:
                shortest[i] = -1
        
        return shortest