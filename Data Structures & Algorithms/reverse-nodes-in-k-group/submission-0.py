# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy, cur = ListNode(0, head), head
        group_pre = dummy

        def get_kth(n: ListNode, k: int) -> ListNode:
            while n and k > 0:
                n = n.next
                k -= 1
            return n

        
        while True:
            knode = get_kth(group_pre, k)
            if not knode:
                break

            # Initialize `pre = group_next` because 
            # the first node in the group becomes the tail after reversal,
            # so `node.next` = pre connects it directly to the start of the next group.
            group_next = knode.next
            pre, node = group_next, cur
            for _ in range(k):
                temp = node.next
                node.next = pre
                pre = node
                node = temp
            
            # after a reverse: cur -> knode, knode -> cur
            group_pre.next = knode
            group_pre = cur
            cur = group_next
        return dummy.next
                
