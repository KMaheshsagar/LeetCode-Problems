class Solution:
    def countNodes(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
      
        # Calculate left and right heights
        left_height = self.get_left_height(root)
        right_height = self.get_right_height(root)
      
        # If heights are equal, tree is perfect
        if left_height == right_height:
            return (2 ** left_height) - 1
      
        # Otherwise, recursively count
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)
  
    def get_left_height(self, node):
        height = 0
        while node:
            height += 1
            node = node.left
        return height
  
    def get_right_height(self, node):
        height = 0
        while node:
            height += 1
            node = node.right
        return height