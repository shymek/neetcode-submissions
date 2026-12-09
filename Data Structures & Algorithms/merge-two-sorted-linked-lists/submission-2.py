# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # here it's going to be an if for the smallest head
        # so we just keep track
        
        result = ListNode(-1000)
        curr = result

        l1head = list1
        l2head = list2

        while l1head is not None or l2head is not None:
            # now we pick the smaller, disconnect it and move on
            if l1head is None:
                curr.next = l2head
                l2head = None
                continue
            if l2head is None:
                curr.next = l1head
                l1head = None
                continue
            if l1head.val <= l2head.val:
                tmp = l1head.next
                l1head.next = None
                curr.next = l1head
                l1head = tmp
                curr = curr.next
            else:
                tmp = l2head.next
                l2head.next = None
                curr.next = l2head
                l2head = tmp
                curr = curr.next


        return result.next