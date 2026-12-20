class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        reverse_post = deque()
        on_stack = set()
        visit = [False] * numCourses
        graph = [[] for _ in range(numCourses)]
        for prerequisite in prerequisites:
            graph[prerequisite[1]].append(prerequisite[0])
        
        has_cycle = [False]

        def dfs(v):
            on_stack.add(v)
            visit[v] = True

            for w in graph[v]:
                if has_cycle[0]:
                    return
                elif not visit[w]:
                    dfs(w)
                elif w in on_stack:
                    has_cycle[0] = True
                    return
            
            # Differnt from Java Stack, since python not iterate deque LIFO
            reverse_post.appendleft(v)
            on_stack.remove(v)
        
        for v in range(numCourses):
            if not visit[v]:
                dfs(v)
        
        return [] if has_cycle[0] else list(reverse_post)
