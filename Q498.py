from collections import defaultdict
class Solution:
    def findDiagonalOrder(self, mat: list[list[int]]) -> list[int]:
        m = len(mat)
        n = len(mat[0])
        diagonal_values = defaultdict(list)
        
        for r in range(m):
            for c in range(n):
                diagonal_values[r + c].append(mat[r][c])
        
        out = []
        for diagonal in range(m + n - 1):
            if diagonal % 2 == 0:
                out.extend(diagonal_values[diagonal][::-1])
            else:
                out.extend(diagonal_values[diagonal])
            
        return out