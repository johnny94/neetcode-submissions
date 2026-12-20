class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        max_area = 0
        visit = set()

        def dfs(r, c):
            if not (0 <= r < rows and 0 <= c < cols):
                return 0
            
            if (r, c) in visit or grid[r][c] == 0:
                return 0

            area = 1
            visit.add((r, c))
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                area += dfs(r + dr, c + dc)
            
            return area
        
        for r in range(rows):
            for c in range(cols):
                if (r, c) not in visit and grid[r][c] == 1:
                    max_area = max(max_area, dfs(r, c))
        
        return max_area