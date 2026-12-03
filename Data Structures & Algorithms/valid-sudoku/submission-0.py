class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        # every row/column shouldn't have repetative numbebr
        # for a grid of 3*3 starting from 0,3,6 shouldn't have repetative number (1-9)

        
        for i in range(len(board)):
            
            column_map = set()
            row_map = set()
            for j in range(len(board[i])):

                row_val = board[i][j]
                col_val = board[j][i]

                if row_val in row_map:
                    return False
                elif row_val != '.':
                    row_map.add(row_val)

                if col_val in column_map:
                    return False
                elif col_val != '.':
                    column_map.add(col_val)

                grid_set = set()
                if i%3 == 0 and j%3 ==0:
                    for row in range(i, i+3):
                        for col in range(j, j+3):
                            if board[row][col] == '.':
                                continue
                            if board[row][col] in grid_set:
                                return False
                            else:
                                grid_set.add(board[row][col])


        return True
