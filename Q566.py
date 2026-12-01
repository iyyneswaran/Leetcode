class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        m = len(mat)
        n = len(mat[0])
        if m * n != r * c:
            return mat

        reshaped_mat = [[0] * c for _ in range(r)]
        for i in range(m * n):
            reshaped_mat[i // c][i % c] = mat[i // n][i % n]

        return reshaped_mat
