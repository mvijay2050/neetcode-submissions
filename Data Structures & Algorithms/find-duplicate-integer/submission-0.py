class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        

        m = set()
        res = 0
        for num in nums:
            if num in m:
                res = num
                break
            else:
                m.add(num)

        return res
