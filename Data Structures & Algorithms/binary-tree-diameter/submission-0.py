# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = [0]

        def dfs(root):
            if root == None:
                return 0
            
            left_depth = dfs(root.left)
            right_depth = dfs(root.right)

            diameter[0] = max(diameter[0], left_depth + right_depth)

            return 1 + max(left_depth, right_depth)
        
        dfs(root)

        return diameter[0]