class Solution:
    def hasPathSum(self, root, targetSum):
        if not root:
            return False

        # Nếu là node lá
        if not root.left and not root.right:
            return targetSum == root.val

        # Trừ giá trị node hiện tại
        targetSum -= root.val

        return (self.hasPathSum(root.left, targetSum) or
                self.hasPathSum(root.right, targetSum))
