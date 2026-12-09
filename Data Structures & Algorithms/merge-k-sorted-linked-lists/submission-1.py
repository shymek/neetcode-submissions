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
            lowest = heapq.heappop(h)
            if lowest[2].next is not None:
                next_el = lowest[2].next
                heapq.heappush(h, (next_el.val, lowest[1], next_el))
            curr.next = lowest[2]
            curr = curr.next

        return dummy.next