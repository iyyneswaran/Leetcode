class Solution:
    def matrixBlockSum(self, mat: list[list[int]], k: int) -> list[list[int]]:
        m = len(mat)
        n = len(mat[0])
        p_s = [[0] * (n + 1) for _ in range(m + 1)]
        for r in range(m):
            for c in range(n):
                p_s[r + 1][c + 1] = mat[r][c] + p_s[r][c + 1] + p_s[r + 1][c] - p_s[r][c]
        
        out = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                r1 = max(0, i - k)
                c1 = max(0, j - k)
                r2 = min(m - 1, i + k)
                c2 = min(n - 1, j + k)
                pr1, pc1 = r1 + 1, c1 + 1
                pr2, pc2 = r2 + 1, c2 + 1
                out[i][j] = p_s[pr2][pc2] - p_s[pr1 - 1][pc2] - p_s[pr2][pc1 - 1] + p_s[pr1 - 1][pc1 - 1]
            
        return out
