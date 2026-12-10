class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        intervals = sorted(intervals)
        
        _, prev_e = intervals[0]
        ans = [intervals[0]]
        for i in range(1, len(intervals)):
            cur_s, cur_e = intervals[i]
            if prev_e >= cur_s:
                if cur_e > prev_e:
                    ans[-1][1] = cur_e  
                    prev_e = cur_e
            else:
                ans.append(intervals[i])
                prev_e = cur_e

                
        
        return ans

