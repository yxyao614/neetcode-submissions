# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1: return list2
        if not list2: return list1
        dumb = ListNode(0)
        curr = dumb
        n1, n2 = list1, list2
        while n1 and n2:
            if n1.val <= n2.val:
                curr.next = n1
                curr = n1
                n1 = n1.next
            else:
                curr.next = n2
                curr = n2
                n2 = n2.next
        if not n1: curr.next = n2
        if not n2: curr.next = n1
        return dumb.next










        while n1 and n2:
            if n1.val <= n2.val:
                print(n1.val, n2.val)
                if not n1.next:
                    n1.next = n2
                    return dumb.next
                next1 = n1.next
                n1.next = n2
                print(n2.val)
                n1 = next1
            else:
                print(n2.val, n1.val)
                if not n2.next:
                    n2.next = n1
                    return dumb.next
                next2 = n2.next
                n2.next = n1
                print(n1.val)
                n2 = next2
        return dumb.next
        
            