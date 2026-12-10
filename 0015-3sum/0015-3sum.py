class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        ans_set = set()

        nums = sorted(nums)
        for i in range(len(nums) - 2):
            right = len(nums) - 1
            left = i + 1
            while left < right:
                if nums[i] + nums[left] + nums[right] == 0:
                    ans_set.add((nums[i], nums[left], nums[right]))
                    right -= 1
                    left += 1
                elif nums[i] + nums[left] + nums[right] > 0:
                    right -= 1
                else:
                    left += 1

        ans = []
        for l in ans_set:
            ans.append(list(l))

        return ans 

