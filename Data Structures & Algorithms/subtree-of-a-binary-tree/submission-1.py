# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        

        if not root and not subRoot:
            return True
        if (root and not subRoot) or (subRoot and not root):
            return False
         
        def check_tree(p,q):

            if not p and not q:
                return True
            if (p and not q) or ( q and not p) or (p.val!=q.val):
                return False

            return check_tree(p.left, q.left) and check_tree(p.right, q.right)

        if check_tree(root, subRoot):
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
