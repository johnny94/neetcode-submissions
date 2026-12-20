# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count = 0
        temp = head
        while temp:
            count += 1
            temp = temp.next
        
        if count == 1: return None
        if count == n: return head.next

        temp = head
        i = 1
        while temp:
            if i == count - n:
                temp.next = temp.next.next
                break
            temp = temp.next
            i += 1
        
        return head
            


        