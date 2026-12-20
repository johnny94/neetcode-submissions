class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])
        pac, atl = set(), set()

        def dfs(r, c, from_pac, prev = -1):
            if not (0 <= r < rows and 0 <= c < cols):
                return
            
            if prev > heights[r][c]:
                return
            
            if from_pac and (r, c) in pac:
                return
            
            if not from_pac and (r, c) in atl:
                return
            
            if from_pac:
                pac.add((r, c))
            else:
                atl.add((r, c))
            
            for dr, dc in [(1, 0), (0, -1),(-1, 0), (0, 1)]:
                dfs(r + dr, c + dc, from_pac, heights[r][c])
            
        
        for col in range(cols):
            dfs(0, col, True)
        
        for row in range(rows):
            dfs(row, 0, True)
        
        for col in range(cols):
            dfs(rows -1 , col, False)
        
        for row in range(rows):
            dfs(row, cols - 1, False)

        answer = []
        for r in range(rows):
            for c in range(cols):
                if (r, c) in pac and (r, c) in atl:
                    answer.append([r, c])
        
        return answer

        
        