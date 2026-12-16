class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        self.prev: int | None = None

        def inorder(node: TreeNode | None) -> bool:
            if node is None:
                return True

            if not inorder(node.left):
                return False

            if self.prev is not None and node.val <= self.prev:
                return False
            self.prev = node.val

            return inorder(node.right)

        return inorder(root)
