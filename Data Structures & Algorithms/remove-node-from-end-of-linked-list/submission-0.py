# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        count = 0
        tmp = head
        while tmp:
            tmp = tmp.next
            count += 1

        # nth from last =. count-n
        index = count-n
        tmp = head
        count = 0
        prev = head

        if index == 0:
            return head.next

        while tmp:
            
            
            if index == count:
                prev.next = tmp.next
                break
            else:
                count += 1
                prev = tmp
                tmp = tmp.next

        
        return head
