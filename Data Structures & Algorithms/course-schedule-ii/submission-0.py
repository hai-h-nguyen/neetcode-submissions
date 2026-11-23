class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = {}

        for i in range(numCourses):
            adj[i] = []
        
        for src, dst in prerequisites:
            adj[src].append(dst)
        
        visit = set()
        path = set()
        ans = []

        def dfs(src):
            if src in visit:
                return True
            
            if src in path:
                return False
            
            path.add(src)
            for neighbor in adj[src]:
                if not dfs(neighbor):
                    return False
            visit.add(src)
            path.remove(src)
            ans.append(src)
            return True
        
        for src, dst in prerequisites:
            if not dfs(src):
                return []
        
        print(ans)
        remain = []
        for i in range(numCourses):
            if i not in ans:
                remain.append(i)
        return ans + remain

            