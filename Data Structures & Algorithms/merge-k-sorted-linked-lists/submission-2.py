# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0: return None
        if len(lists) == 1: return lists[0]
        m = len(lists) // 2
        #print(m)
        left = self.mergeKLists(lists[:m])
        right = self.mergeKLists(lists[m:])
        #print(f"merge {left.val}, {right.val}")
        return self.merge(left, right)
    
    def merge(self, left, right):
        #left, right = leftList[0], rightList[0]
        res = ListNode()
        dummy = res
        while left and right:
            if left.val <= right.val:
                res.next = left
                left = left.next
            else:
                res.next = right
                right = right.next
            res = res.next
        if left:
            res.next = left
        elif right:
            res.next = right
        """
        node = dummy.next
        while node:
            print(node.val)
            node = node.next
        """
        return dummy.next
            

            