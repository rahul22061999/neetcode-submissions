# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # bfs traversal since we need to traverse the breath and build a new tree inverted 
        if not root:
            return None

        root.left, root.right = root.right, root.left 

        self.invertTree(root.left)
        self.invertTree(root.right)

        return root
                



        

