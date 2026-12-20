class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        visit = set()
        rows, cols = len(board), len(board[0])

        def dfs(r, c, index):
            if not (0 <= r < rows and 0 <= c < cols) or (r, c) in visit:
                return False

            if board[r][c] != word[index]:
                return False

            if index == len(word) - 1:
                return True
            
            visit.add((r, c))

            res = (dfs(r + 1, c, index + 1) or 
                dfs(r - 1, c, index + 1) or
                dfs(r, c + 1, index + 1) or
                dfs(r, c - 1, index + 1))

            visit.remove((r, c))

            return res
        
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0]:
                    if dfs(r, c, 0):
                        return True
        
        return False
        