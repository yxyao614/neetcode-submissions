# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        hashMap = {}
        node = head
        count = 0
        while node:
            hashMap[count] = node
            node = node.next
            count += 1
        if count == 1: return
        #print(count)
        node = head
        i = 0
        newCount = 0
        first, second = ListNode(0), ListNode(0)
        while newCount < count:
            first = hashMap[i]
            second = hashMap[count-i-1]
            first.next = second
            newCount += 2
            if newCount == count:
                break
            i += 1
            first = hashMap[i]
            second.next = first
            if (newCount + 1) == count:
                second = first
                break
        second.next = None
        return

