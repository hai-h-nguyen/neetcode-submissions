# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, maxVal):
            if not node:
                return 0
            
            # check if the current node is good
            if node.val >= maxVal:
                res = 1
            else:
                res = 0
            # update the maxVal so far
            maxVal = max(maxVal, node.val)
            
            res += dfs(node.left, maxVal)
            res += dfs(node.right, maxVal)

            return res
        if not root:
            return 0
        return dfs(root, root.val)