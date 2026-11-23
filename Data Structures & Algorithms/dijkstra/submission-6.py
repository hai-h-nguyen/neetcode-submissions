class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = {}
        for i in range(n):
            adj[i] = []

        for srcc, dst, w in edges:
            adj[srcc].append([dst, w])
        
        shortest =  {}
        minHeap = [[0, src]]

        while minHeap:
            w1, node = heapq.heappop(minHeap)
            if node in shortest:
                continue
            
            shortest[node] = w1
            for n2, w2 in adj[node]:
                if n2 not in shortest:
                    heapq.heappush(minHeap, [w1 + w2, n2])
        # Fill in missing nodes
        for i in range(n):
            if i not in shortest:
                shortest[i] = -1

        return shortest


