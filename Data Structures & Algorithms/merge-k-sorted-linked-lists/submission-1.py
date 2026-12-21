from heapq import *
from collections import *

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        minhp: list[tuple[int,int,ListNode]] = []
        for idx, node in enumerate(lists):
            if node:
                heappush(minhp, (node.val, idx, node))
        
        dummy = ListNode(0)
        cur = dummy
        while minhp:
            val, idx, node = heappop(minhp)
            if node.next:
                heappush(minhp, (node.next.val, idx, node.next))    
            cur.next = node
            cur = node
        return dummy.next
