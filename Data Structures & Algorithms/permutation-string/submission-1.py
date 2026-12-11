class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        s1map = {}
        s2map = {}

        if len(s1) > len(s2):
            return False

        for i in range(len(s1)):
            s1map[s1[i]] = s1map.get(s1[i],0) + 1
            s2map[s2[i]] = s2map.get(s2[i],0) + 1

        n = len(s1)

        if s1map == s2map:
            return True

        for i in range(n, len(s2)):
            s2map[s2[i]] = s2map.get(s2[i],0) + 1
            s2map[s2[i-n]] = s2map.get(s2[i-n],0) - 1

            if s2map.get(s2[i-n]) == 0:
                s2map.pop(s2[i-n],0)

            if s1map == s2map:
                return True

        return False