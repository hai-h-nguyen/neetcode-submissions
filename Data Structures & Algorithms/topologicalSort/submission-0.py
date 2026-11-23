class Solution:
    def topologicalSort(self, n: int, edges: List[List[int]]) -> List[int]:
        adj = {}

        for i in range(n):
            adj[i] = []
        
        for s, d in edges:
            adj[s].append(d)
        
        visit = set()
        visiting = set()
        topSort = []

        def dfs(i):
            if i in visit:
                return True
            if i in visiting:
                return False
            
            visiting.add(i)
            for nei in adj[i]:
                if not dfs(nei):
                    return False
            
            visit.add(i)
            topSort.append(i)
            visiting.remove(i)

            return True
        
        for i in range(n):
            if not dfs(i):
                return []
        
        topSort.reverse()
        return topSort

