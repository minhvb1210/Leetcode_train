from builtins import len, range


class Solution:
    def removeElement(self, nums, val):
        k = 0  # vị trí ghi phần tử != val

        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1

        return k
