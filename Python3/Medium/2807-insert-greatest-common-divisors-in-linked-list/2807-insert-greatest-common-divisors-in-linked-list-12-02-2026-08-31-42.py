# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        temp = head
        while head.next:
            dummy = ListNode(gcd(head.val, head.next.val),head.next)
            head.next = dummy
            head = head.next.next
        return temp