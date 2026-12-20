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
        dummy = Node(0)
        cur_new = dummy
        cur_old = head
        mapper = {}
        while cur_old:
            cur_new.next = Node(cur_old.val)
            mapper[cur_old] = cur_new.next

            cur_new = cur_new.next
            cur_old = cur_old.next
        
        cur_old = head
        while cur_old:
            if cur_old.random:
                mapper[cur_old].random = mapper[cur_old.random]
            else:
                mapper[cur_old].random = None
            cur_old = cur_old.next
        
        return dummy.next