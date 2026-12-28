# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        def solve(root, curr):
            if not curr:
                return root
            newRoot = solve(root, curr.next)
            if not newRoot: return None
            if newRoot == curr or newRoot.next == curr:
                curr.next = None
                return None
            tmp = newRoot.next
            newRoot.next = curr
            curr.next = tmp
            return tmp
        

        node = solve(head, head.next)