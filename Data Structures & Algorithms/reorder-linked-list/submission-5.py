# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head.next: return
        curr = head
        def solve(node):
            nonlocal curr
            if not node:
                return
            nodeNext = node.next
            solve(nodeNext)
            if curr == 0:
                return
            if curr.next == node:
                node.next = None
                #print(node.val, None)
                curr = 0
                return
            currNext = curr.next
            curr.next = node
            #print(curr.val, node.val)
            node.next = currNext
            #print(node.val, currNext.val)

            if currNext.next == node: 
                currNext.next = None
                #print(currNext.val, None)
                curr = 0
            else:
                curr = currNext
                #print(f"current = {curr.val}")
            return

        solve(head)