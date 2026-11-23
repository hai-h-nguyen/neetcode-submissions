# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True
        
        if not root:
            return False
        
        if self.isSameTree(root, subRoot):
            return True
        
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
    
    def isSameTree(self, tree_a, tree_b):
        if not tree_a and not tree_b:
            return True
        
        if tree_a and tree_b and tree_a.val == tree_b.val:
            return self.isSameTree(tree_a.left, tree_b.left) and self.isSameTree(tree_a.right, tree_b.right)
            
        
        return False
