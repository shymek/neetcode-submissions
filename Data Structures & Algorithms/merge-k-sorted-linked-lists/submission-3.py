# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        h = []
        dummy = ListNode("-100000")
        curr = dummy

        for i, node in enumerate(lists):
            if node is not None:
                heapq.heappush(h, (node.val, i, node))

        
        while h:
            _, i, node = heapq.heappop(h)
            if node.next is not None:
                heapq.heappush(h, (node.next.val, i, node.next))
            curr.next = node
            curr = curr.next

        return dummy.next