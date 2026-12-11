class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        S = [nums[0]]

        for i in range(1, len(nums)):
            S.append(S[i-1] + nums[i])
        
        left = 0
        l_sum = max(nums)
        for right in range(1, len(S)):
            if S[right] - S[left] <= l_sum:
                if S[right] < S[left]:
                    left = right
            elif S[right] - S[left] > l_sum:
                l_sum = S[right] - S[left]
        
        return max(l_sum, max(S))

