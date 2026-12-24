# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
            merge_list_head = ListNode()
            merge_counter = merge_list_head

            while list1 and list2:
                if list1.val < list2.val:
                    merge_counter.next = list1
                    merge_counter = list1
                    list1 = list1.next
                else:
                    merge_counter.next = list2
                    merge_counter = list2
                    list2 = list2.next

            merge_counter.next = list1 if list1 else list2
            return merge_list_head.next
