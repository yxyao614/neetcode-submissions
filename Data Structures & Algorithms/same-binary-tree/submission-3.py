# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        stack = []
        stack.append(p)
        stack.append(q)
        while stack:
            node2 = stack.pop()
            node1 = stack.pop()
            if node1 and node2:
                if node1.val != node2.val: return False
                stack.append(node1.left)
                stack.append(node2.left)
                stack.append(node1.right)
                stack.append(node2.right)
            if (not node1 and node2) or (node1 and not node2): return False
        return True



            