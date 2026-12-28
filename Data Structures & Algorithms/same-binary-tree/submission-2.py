# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        q1 = deque()
        q2 = deque()
        if p: q1.append(p)
        if q: q2.append(q)
        while (len(q1) == len(q2)) and q1:
            for i in range(len(q1)):
                node1 = q1.popleft()
                node2 = q2.popleft()
                if node1 and node2:
                    if node1.val != node2.val: return False
                    q1.append(node1.left)
                    q1.append(node1.right)
                    q2.append(node2.left)
                    q2.append(node2.right)
                elif (not node1 and node2) or (node1 and not node2): return False   
        if len(q1) != len(q2): return False
        return True