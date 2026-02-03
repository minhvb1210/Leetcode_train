from builtins import min


class Solution:
    def minDepth(self, root):
        if not root:
            return 0

        # Nếu không có con trái
        if not root.left:
            return self.minDepth(root.right) + 1

        # Nếu không có con phải
        if not root.right:
            return self.minDepth(root.left) + 1

        # Có cả hai con
        return min(self.minDepth(root.left),
                   self.minDepth(root.right)) + 1
