# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        first_num: str = ""
        current_node_l1: Node = l1
        while current_node_l1.next is not None:
            first_num = first_num + f"{current_node_l1.val}"
            current_node_l1 = current_node_l1.next
        first_num = first_num + f"{current_node_l1.val}"

        second_num: str = ""
        current_node_l2: Node = l2
        while current_node_l2.next is not None:
            second_num = second_num + f"{current_node_l2.val}"
            current_node_l2 = current_node_l2.next
        second_num = second_num + f"{current_node_l2.val}"

        total: int = int(first_num[::-1]) + int(second_num[::-1])
        sum_head: ListNode = ListNode()
        sum_tail: ListNode = ListNode()

        for char in reversed(str(total)):
            current_node = ListNode(int(char))
            if sum_head.next is None:
                sum_head.next = current_node
            else:
                sum_tail.next = current_node
            sum_tail = current_node

        return sum_head.next
