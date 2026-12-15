# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findSecondMinimumValue(self, root: TreeNode | None) -> int:
        vals = set()

        def inorder(root: TreeNode | Node) -> list[int]:
            if root is None:
                return []

            result = []

            result.extend(inorder(root.left))
            result.append(root.val)
            result.extend(inorder(root.right))

            return result

        vals = set(inorder(root))    

        if len(vals) < 2:
            return -1

        vals.remove(min(vals))
        return min(vals)