from builtins import len


class Solution:
    def lengthOfLastWord(self, s):
        s = s.strip()          # xóa khoảng trắng đầu & cuối
        words = s.split()      # tách thành các từ
        return len(words[-1])  # độ dài từ cuối