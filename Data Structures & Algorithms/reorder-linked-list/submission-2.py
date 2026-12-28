# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head: return
        nodeList = []
        node = head
        while node:
            nodeList.append(node)
            node = node.next
        i, j = 0, len(nodeList)-1
        while i < j:
            nodeList[i].next = nodeList[j]
            if j > (i+1):
                nodeList[j].next = nodeList[i+1]
            i += 1
            j -= 1
        if i == j: nodeList[j].next = None
        else: nodeList[j+1].next = None
        return
