# Runtime: 5 ms
# Memory: 21.8 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        maxi = 0
        def f(root):
            nonlocal maxi
            if root==None:
                return 0

            a = f(root.left)
            b = f(root.right)
            maxi = max(maxi , a+b)
            return 1 + max(a,b)
        f(root)
        return maxi