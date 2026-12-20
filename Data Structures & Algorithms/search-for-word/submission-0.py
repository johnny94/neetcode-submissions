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

            matched = []
            for dr, dc in [(1, 0), (-1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                matched.append(dfs(nr, nc, index + 1))

            visit.remove((r, c))

            return any(matched)
        
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0]:
                    if dfs(r, c, 0):
                        return True
        
        return False
        