class Solution:
    def trap(self, height: List[int]) -> int:
        

        # tower can hold water if there is one bar higher than self on both the sides
        # if I move from left and right and for each tower make note of high tower left and right to it

        # I only need to do it for 1 to length-1 and ignore first and last

        l = 0
        r = len(height)-1
        max_l = height[0]
        max_r = height[-1]

        trapped_water = 0

        while l < r:
            if max_l < max_r:
                l += 1
                water = max_l - height[l]
                if max_l< height[l]:
                    max_l = height[l]
            else:
                r -= 1
                water = max_r - height[r]
                if max_r< height[r]:
                    max_r = height[r]

            if water >0:
                trapped_water +=  water


        return trapped_water
