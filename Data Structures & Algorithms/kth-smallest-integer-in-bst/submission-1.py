# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def inorder(node, curr, k):
            if not node:
                return curr, None
            leftRank, answer = inorder(node.left, curr, k)
            if answer is not None: 
                return leftRank, answer
            rank = leftRank + 1
            if rank == k:
                return rank, node.val
            rightRank, answer = inorder(node.right, rank, k)
            return rightRank, answer
        _, answer = inorder(root, 0, k)
        return answer