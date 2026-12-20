class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        on_stack = set()
        visit = [False] * numCourses
        graph = [[] for i in range(numCourses)]
        for prerequisite in prerequisites:
            graph[prerequisite[0]].append(prerequisite[1])

        cycle = [False]

        def dfs(v):
            on_stack.add(v)
            visit[v] = True
            
            for w in graph[v]:
                if cycle[0]: 
                    return
                elif not visit[w]:
                    dfs(w)
                elif w in on_stack:
                    cycle[0] = True

            on_stack.remove(v)

        for v in range(numCourses):
            if not visit[v]:
                dfs(v)
        
        return not cycle[0]
        


