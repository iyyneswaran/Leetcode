class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        length = len(mat)
        total_sum = 0
        for i in range(length):
            left = mat[i][i]
            right = mat[i][length - 1 - i]
            if [i, i] == [i, length - 1 - i]:
                total_sum += left
            else:
                total_sum += left + right
        
        return total_sum