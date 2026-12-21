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
        

        start = head
        
        map = {}
        while start :
            n = Node(start.val, start.next, start.random)
            map[start] = n
            start = start.next

        start = head
        while start:
            n = map.get(start)
            
            n.next = map.get(start.next)
            n.random = map.get(start.random)
            start = start.next


        return map.get(head)