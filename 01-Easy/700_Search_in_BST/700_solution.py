"""
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        temp = root
        while temp is not None:
            if val < temp.val:
                temp = temp.left
            elif val > temp.val:
                temp = temp.right
            else:
                return temp
        return None
"""

# NOTE: this is optimal solution.
# * There is recursive solution too, do it later!

# * Time complexity: O(nlogn) if balanced, O(n) worst case if skewed into a straight line.
# * Space complexity: O(1) --> only uses one pointer (temp)
