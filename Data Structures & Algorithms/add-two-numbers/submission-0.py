# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        curr = dummy
        carry = 0

        while l1 or l2:
            if l1:
                a = l1.val
            else:
                a = 0
            
            if l2:
                b = l2.val
            else:
                b = 0
            
            c = a + b + carry
            carry = c//10

            curr.next = ListNode(c%10)
            
            curr = curr.next
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        if (carry > 0):
            curr.next = ListNode(carry)

        return dummy.next