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

        while l1head and l2head:
            if l1head.val <= l2head.val:
                curr.next = l1head
                l1head = l1head.next
            else:
                curr.next = l2head
                l2head = l2head.next
            curr = curr.next

        
        curr.next = l1head or l2head


        return result.next