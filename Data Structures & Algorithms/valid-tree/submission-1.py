class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = [[] for i in range(n)]
        for edge in edges:
            graph[edge[0]].append(edge[1])
            graph[edge[1]].append(edge[0])
        
        visited = [False for i in range(n)]
        def dfs(node, parent):
            visited[node] = True
            for i in graph[node]:
                if i == parent:
                    continue
                
                if visited[i]:
                    return False
                
                if not dfs(i, node):
                    return False
            
            return True

        return dfs(0, -1) and all(visited)