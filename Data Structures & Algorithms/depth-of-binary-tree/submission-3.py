# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # def dfs(node):
        #     if not node:
        #         return 0 
            

        #     left = 1 + dfs(node.left)
        #     right = 1 + dfs(node.right)

        #     return max(left, right)

        # return dfs(root)
        
        # bfs method

        if not root:
            return 0

        queue = deque([root])
        max_level = 0
        while queue:
            for _ in range(len(queue)):
                node = queue.popleft()

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            
            max_level +=1
        return max_level
            


        