# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        def solve(node, count):
            if not node:
                return (0, None)
            newCount, prevNode = solve(node.next, count)
            if newCount == -2:
                return (-2, None)
            newCount += 1
            if newCount == n+1:
                node.next = prevNode
                return (-2, None)
            return (newCount, node.next)

        dummy = ListNode(0, head)
        c, n = solve(dummy, -1)
        #if not dummy.next: return None
        return dummy.next