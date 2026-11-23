class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:

        adjList = [[] for _ in range(n)]
        for s, e, w in edges:
            adjList[s].append([e, w])

        print(adjList)

        shortest = {}
        minHeap = [[0, src]]

        while minHeap:
            w, node = heapq.heappop(minHeap)

            if node in shortest:
                continue
            
            shortest[node] = w

            for n2, w2 in adjList[node]:
                if n2 not in shortest:
                    heapq.heappush(minHeap, [w+w2, n2])

        # Fill in missing nodes
        for i in range(n):
            if i not in shortest:
                shortest[i] = -1

        return shortest


        