class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        visit = set()

        def dfs(x, y):
            if x == len(grid[0]) or y == len(grid) or x < 0 or y < 0:
                return

            if (y, x) in visit or grid[y][x] == "0":
                return
            
            visit.add((y, x))
            dfs(x + 1, y)
            dfs(x, y + 1)
            dfs(x - 1, y)
            dfs(x, y - 1)
            

        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if not (y, x) in visit and grid[y][x] == "1":
                    count += 1
                    dfs(x, y)
        
        return count

                        
            

        