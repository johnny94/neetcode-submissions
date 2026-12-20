class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]
        visited = [False for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        count = 0

        def dfs(node):
            visited[node] = True
            for u in graph[node]:
                if not visited[u]:
                    dfs(u)
        
        for s in range(n):
            if not visited[s]:
                dfs(s)
                count += 1
        
        return count