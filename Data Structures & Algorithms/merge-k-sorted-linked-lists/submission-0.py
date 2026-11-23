# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists or len(lists) == 0:
            return None
        stack = []

        for i in range(len(lists)):
            stack.append(lists[i])
        
        while len(stack) > 1:
            list_a = stack.pop()
            list_b = stack.pop()

            merged_list = self.mergeTwoLists(list_a, list_b)
            stack.append(merged_list)
        
        return stack[0]

        
    def mergeTwoLists(self, list_a: ListNode, list_b: ListNode) -> ListNode:
        first, second = list_a, list_b
        dummy = ListNode(0)
        head = dummy

        while first and second:
            if first.val <= second.val:
                head.next = first
                first = first.next
            else:
                head.next = second
                second = second.next
            head = head.next
        
        if first:
            head.next = first
            first = first.next
        
        if second:
            head.next = second
            second = second.next

        return dummy.next
        
        

