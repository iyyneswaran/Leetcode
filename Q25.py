# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or k <= 1:
            return head

        dummy = ListNode(0, head)
        group_prev = dummy

        while True:
            k_nodes = group_prev
            for _ in range(k):
                k_nodes = k_nodes.next
                if not k_nodes:
                    return dummy.next

            group_next = k_nodes.next

            prev = group_next
            curr = group_prev.next
            while curr != group_next:
                next_node = curr.next
                curr.next = prev
                prev = curr
                curr = next_node

            new_group_tail = group_prev.next
            group_prev.next = k_nodes
            group_prev = new_group_tail