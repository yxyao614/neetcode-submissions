# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def serialize(self, root):
        res = []
        def dfs(root):
            if not root:
                res.append("$#")
                return
            res.append("$")
            res.append(str(root.val))
            dfs(root.left)
            dfs(root.right)
        dfs(root)
        return "".join(res)

    def z_function(self, s):
        z = [0] * len(s)
        l, r = 0, 0
        for i in range(1, len(s)):
            if i <= r: z[i] = min(r-i+1, z[i-l])
            while i+z[i] < len(s) and s[z[i]] == s[i+z[i]]:
                z[i] += 1
            if i+z[i]-1 > r:
                l, r = i, i+z[i]-1
        return z

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        rootL = self.serialize(root)
        subL = self.serialize(subRoot)
        combined = subL + "|" + rootL
        z = self.z_function(combined)
        for i in range(len(subL)+1, len(combined)):
            if z[i] == len(subL): return True
        return False

        
        