class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        mydict = {0:0, 1:0, 2:0, 3:3, 4:3, 5:3, 6:6, 7:6, 8:6}
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] != ".":
                    number = board[i][j]
                    for l in range(len(board)):
                        if board[l][j] == number and l != i:
                            return False
                        elif board[i][l] == number and l != j:
                            return False
                    row = mydict[i]
                    col = mydict[j]
                    for m in range(3):
                        for k in range(3):
                            if board[row+m][col+k] == number and (row+m != i or col+k!=j):
                                return False
        return True