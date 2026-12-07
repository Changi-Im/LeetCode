class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        hmap = {}

        for i in range(len(nums)):
            complement = target - nums[i]
            if hmap.get(complement) is not None:
                return [i, hmap[complement]]
            hmap[nums[i]] = i



