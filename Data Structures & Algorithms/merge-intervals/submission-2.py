class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        mp = {}

        for start, end in intervals:
            mp[start] = mp.get(start, 0) + 1
            mp[end] = mp.get(end, 0) -1

        res = []
        interval = []
        have  = 0

        for i in sorted(mp):
            if not interval:
                interval.append(i)

            have += mp[i]
            if have == 0:
                interval.append(i)
                res.append(interval)
                interval = []
        return res

        