"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        dummy = Node(-1)
        oldToNew = {}
        
        cur = dummy
        while head:
            if head not in oldToNew:
                oldToNew[head] = Node(head.val)
            
            cur.next = oldToNew[head]

            if head.random:
                if head.random not in oldToNew:
                    oldToNew[head.random] = Node(head.random.val)
                cur.next.random = oldToNew[head.random]

            cur = cur.next
            head = head.next
        
        return dummy.next
