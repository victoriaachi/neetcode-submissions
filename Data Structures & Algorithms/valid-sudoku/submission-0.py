import math
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowCheck = set()
        colCheck = set()
        sqCheck = set()
        squares = [set() for i in range(9)]
        for i in range(len(board)):
            rowCheck = set()
            colCheck = set()
            for j in range(len(board)):
                print(f"i: {i} j: {j}")
                index = math.floor(j/3) + 3*math.floor(i/3)
                print(index)
                if board[i][j] != "." and board[i][j] in squares[index]:
                    return False
                elif board[i][j] != ".":
                    squares[index].add(board[i][j])
                if board[i][j] != "." and board[i][j] in rowCheck:
                    return False
                elif board[i][j] != ".":
                    rowCheck.add(board[i][j])
                if board[j][i] != "." and board[j][i] in colCheck:
                    return False
                elif board[j][i] != ".":
                    colCheck.add(board[j][i])
    
        return True
