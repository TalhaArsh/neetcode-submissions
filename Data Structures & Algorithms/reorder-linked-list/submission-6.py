# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow,fast = head,head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        #Now swap second half
        prev = None
        secondHalf = slow.next
        slow.next = None
        while secondHalf:
            temp = secondHalf.next
            secondHalf.next = prev
            prev = secondHalf
            secondHalf = temp
        
        #prev point to inital | head point to start of list:
        l,r = head,prev

        while r:
            temp1 = l.next
            temp2 = r.next
            l.next = r
            r.next = temp1
            l= temp1
            r=temp2
        

