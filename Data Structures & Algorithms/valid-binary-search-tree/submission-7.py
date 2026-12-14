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
        return self.isNodeValid(root, float("-inf"), float("inf"))
    
    def isNodeValid(self, root: Optional[TreeNode], min: float, max: float) -> bool:
        if root is None:
            return True
        if root.val >= max:
            return False
        if root.val <= min:
            return False
        return True and self.isNodeValid(root.left, min=min, max=root.val) and self.isNodeValid(root.right, min=root.val, max=max)