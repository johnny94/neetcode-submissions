# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        dummy = ListNode()
        cur = dummy
        carry = 0
        while l1 and l2:
            cur.next = ListNode((carry + l1.val + l2.val) % 10)
            carry = (carry + l1.val + l2.val) // 10

            l1 = l1.next
            l2 = l2.next
            cur = cur.next
        
        remain = l1 or l2
        if carry != 0 and remain == None:
            cur.next = ListNode(1)
        elif carry == 0:
            cur.next = remain
        else:
            cur.next = remain
            cur = remain
            while cur and carry:
                temp = carry + cur.val
                cur.val = temp % 10
                carry = temp // 10

                if cur.next == None and carry != 0:
                    cur.next = ListNode(1)
                    cur = cur.next

                cur = cur.next
        
        return dummy.next
        
