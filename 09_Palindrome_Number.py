class Solution:
    def isPalindrome(self, x):
        # Số âm hoặc kết thúc bằng 0 (trừ 0) thì không đối xứng
        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        reversed_half = 0

        # Đảo ngược một nửa số
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x //= 10

        return x == reversed_half or x == reversed_half // 10
