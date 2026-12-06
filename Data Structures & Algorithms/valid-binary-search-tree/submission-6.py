# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        return self.isValidNode(root, -1000000000, 1000000000)

    def isValidNode(self, root: Optional[TreeNode], low: int, high: int) -> bool:
        if not root:
            return True
        if root.val <= low:
            return False
        if root.val >= high:
            return False
        return True and self.isValidNode(root.left, low, root.val) and self.isValidNode(root.right, root.val, high)