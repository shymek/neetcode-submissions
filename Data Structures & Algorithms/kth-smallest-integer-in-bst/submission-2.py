# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.elements = []
    
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.dfs(root)
        return self.elements[k - 1]

    def dfs(self, root: Optional[TreeNode]):
        if root:
            self.dfs(root.left)
            if root.val is not None:
                self.elements.append(root.val)
            self.dfs(root.right)
        