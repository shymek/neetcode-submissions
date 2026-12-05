# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        result = 0
        if not root:
            return 0
        q = collections.deque()
        q.append(root)

        while q:
            qLen = len(q)
            did_this_level = False
            for i in range(qLen):
                node = q.popleft()
                if node and not did_this_level:
                    did_this_level = True
                    result += 1
                if node:
                    q.append(node.left)
                    q.append(node.right)
        return result