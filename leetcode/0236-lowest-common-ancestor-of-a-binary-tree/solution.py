# Runtime: 124 ms
# Memory: 49 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def f(node):
            if node==None:
                return False
            a = f(node.left)
            b = f(node.right)
            if node==p or node==q:
                return node

            if a and b:
                return node

            return a or b
        return f(root)

        