class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        hmap = {}

        for s in strs:
            l = []
            for c in s:
                l.append(ord(c))
            l = sorted(l)
            k = 1
            key = 0
            for n in l:
                key += k * n
                k *= 100
            
            if hmap.get(key) is not None:
                hmap[key].append(s)
            else:
                hmap[key] = [s]

        ret = []
        for key in list(hmap.keys()):
            ret.append(hmap[key])

        return ret

        