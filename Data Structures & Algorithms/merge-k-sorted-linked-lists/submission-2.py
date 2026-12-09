# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        dummy = ListNode(-999999)
        curr = dummy
        h = []
        for i, l in enumerate(lists):
            if l is not None:
                heapq.heappush(h, (l.val, i, l))
        
        # we now have the lowest element at the h[0] so while
        # heap is not empty we will just pop the heap -> push the next element of that list to the heap
        # if it's not None
        # add the popped element to current result
        # move curr position
        # return

        while h:
            _, i, node = heapq.heappop(h)
            if node.next is not None:
                heapq.heappush(h, (node.next.val, i, node.next))
            curr.next = node
            curr = curr.next

        return dummy.next