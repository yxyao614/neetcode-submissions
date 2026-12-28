# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        pval, qval = p.val, q.val
        while root:
            if root.val == p.val or root.val == q.val: return root
            if pval < root.val < qval or qval < root.val < pval: return root
            if pval < root.val and qval < root.val: root = root.left
            if pval > root.val and qval > root.val: root = root.right
        