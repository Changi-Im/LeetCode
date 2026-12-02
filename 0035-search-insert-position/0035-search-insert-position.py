class Solution(object):
    def searchInsert(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """

        if target > nums[-1]:
            return len(nums)
        elif target < nums[0]:
            return 0

        sp = 0
        ep = len(nums) - 1
        mid = (sp + ep) // 2

        while sp < ep:
            if nums[mid] == target:
                break
            elif nums[mid] > target:
                ep = mid
            else:
                sp = mid + 1
            mid = (sp + ep) // 2

        return mid
        