# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        total_length: int = 0
        current_node: ListNode = head

        # counting nodes
        while current_node is not None:
            total_length += 1
            current_node = current_node.next

        current_node = head
        prev_to_current = current_node
        current_counter = total_length

        while current_node is not None:
            if current_counter == n:
                if current_node == prev_to_current:
                    head = head.next
                    current_node.next = None
                else:
                    prev_to_current.next = current_node.next
                    current_node.next = None
                break
            else:
                current_counter -= 1
                prev_to_current = current_node
                current_node = current_node.next

        return head
