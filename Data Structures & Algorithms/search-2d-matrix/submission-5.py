class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        numRows = len(matrix)
        lowRow = 0
        hiRow = numRows - 1
        rowFound = False
        while lowRow <= hiRow:
            midRow = (lowRow+hiRow)//2
            length = len(matrix[midRow]) - 1
            if target < matrix[midRow][0]: # target < row
                hiRow = midRow - 1
            elif target > matrix[midRow][length]: # target > row
                lowRow = midRow + 1
            else:
                rowFound = True
                break
        # binary search on the row

        if rowFound is True:
            l = 0
            r = len(matrix[midRow]) - 1
            while l <=r :
                mid = (l+r)//2
                if matrix[midRow][mid] > target:
                    r = mid - 1
                elif matrix[midRow][mid] < target:
                    l = mid + 1
                elif matrix[midRow][mid] == target:
                    return True


        return False