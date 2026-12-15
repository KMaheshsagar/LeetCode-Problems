class Solution:
    def isUnivalTree(self, root: TreeNode | None) -> bool:
        if root is None:
            return True
            
        target = root.val
        
        def dfs(node: TreeNode | None) -> bool:
            if node is None:
                return True
            return node.val == target and dfs(node.left) and dfs(node.right)
            
        return dfs(root)
