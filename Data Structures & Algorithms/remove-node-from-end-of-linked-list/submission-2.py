# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        left, right = head, head
        for i in range(n):
            right = right.next
        if not right:
            return left.next
        while right.next:
            left = left.next
            right = right.next
        #print(left.val)
        tmp = left.next.next
        left.next = tmp
        return head
        