class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        num_column = len(matrix[0])
        left = 0
        right = len(matrix) * len(matrix[0]) - 1

        while left <= right:
            mid = left + (right - left) // 2
            r = mid // num_column
            c = mid % num_column

            if matrix[r][c] == target:
                return True
            elif matrix[r][c] < target:
                left = mid + 1
            else:
                right = mid - 1

        return False 
        