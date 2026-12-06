class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        rows = len(matrix)
        column = len(matrix[0])

        t = 0
        b = rows -1
        l = 0
        r = column -1

        while t <= b:
            mid_row = (t+b)//2

            if matrix[mid_row][0] == target:
                return True
            elif matrix[mid_row][0] < target:
                t = mid_row + 1
            else:
                b = mid_row -1
        if b <0:
            return False
        
        while l <= r:
            mid = (l+r)//2
            if matrix[b][mid] == target:
                return True
            elif matrix[b][mid] < target:
                l = mid + 1
            else:
                r = mid- 1

        return False