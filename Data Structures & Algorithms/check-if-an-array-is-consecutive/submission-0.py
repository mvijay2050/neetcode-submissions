class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:

        seen = set()
        
        if (len(set(nums)) == len(nums)) and (min(nums) == (max(nums) - len(nums) +1)):
            return True
        else:
            return False

            
            