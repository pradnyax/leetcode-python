"""
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        temp = head
        before = None

        while temp:
            after = temp.next
            temp.next = before
            before = temp
            temp = after

        return before
"""


# NOTE:
# * this is the optimal solution
# * Time complexity: O(n)
# * Space complexity: O(1)


# ! there is a recursive version too, let's solve that later.
