class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        # every row/column shouldn't have repetative numbebr
        # for a grid of 3*3 starting from 0,3,6 shouldn't have repetative number (1-9)

        rows = set()
        columns = set()
        grid = set()
        for r in range(len(board)):
            
            for  c in range(len(board[r])):
                val = board[r][c]
                if val == '.':
                    continue

                grid_index = (r//3, c//3)

                if (r,val) in rows or (c,val) in columns or (grid_index, val) in grid:
                    return False

                rows.add((r, val))
                columns.add((c, val))
                grid.add((grid_index, val))
                
                              

        return True
