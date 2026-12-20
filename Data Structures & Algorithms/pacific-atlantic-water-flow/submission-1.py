class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])
        pac, atl = set(), set()

        def dfs(r, c, visit, prev_height):
            if not (0 <= r < rows and 0 <= c < cols):
                return
            
            if prev_height > heights[r][c]:
                return
            
            if (r, c) in visit:
                return
            
            visit.add((r, c))
            
            for dr, dc in [(1, 0), (0, -1),(-1, 0), (0, 1)]:
                dfs(r + dr, c + dc, visit, heights[r][c])
            
        
        for col in range(cols):
            dfs(0, col, pac, heights[0][col])
            dfs(rows - 1 , col, atl, heights[rows -1][col])
        
        for row in range(rows):
            dfs(row, 0, pac, heights[row][0])
            dfs(row, cols - 1, atl, heights[row][cols - 1])

        answer = []
        for r in range(rows):
            for c in range(cols):
                if (r, c) in pac and (r, c) in atl:
                    answer.append([r, c])
        
        return answer

        
        