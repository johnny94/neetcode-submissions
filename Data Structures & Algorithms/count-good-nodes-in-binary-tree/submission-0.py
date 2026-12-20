# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        answer = [0]

        def dfs(root, path_max):
            if not root:
                return
            
            if root.val >= path_max:
                answer[0] += 1
                path_max = root.val
            
            dfs(root.left, path_max)
            dfs(root.right, path_max)
        
        dfs(root, float('-inf'))

        return answer[0]
            
