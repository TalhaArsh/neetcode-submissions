class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i in range(len(matrix)):
            if target >= matrix[i][0] and target <= matrix[i][-1]:
                if target == matrix[i][0] or target == matrix[i][-1]:
                    return True
                l,r = 0 , len(matrix[i]) - 1
                while (l < r):
                    midpoint = (l + r  ) // 2
                    if (matrix[i][midpoint]) == target:
                        return True
                    elif (matrix[i][midpoint]) > target:
                        r = midpoint - 1
                    else:
                        l = midpoint + 1

        return False
