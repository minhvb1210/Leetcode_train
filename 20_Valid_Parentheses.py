class Solution:
    def isValid(self, s):
        stack = []
        mapping = {
            ')': '(',
            ']': '[',
            '}': '{'
        }

        for ch in s:
            # Nếu là ngoặc đóng
            if ch in mapping:
                if not stack or stack[-1] != mapping[ch]:
                    return False
                stack.pop()
            else:
                # Ngoặc mở
                stack.append(ch)

        return not stack
