mat = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

n = len(mat)

for r in range(n):
    for c in range(r + 1, n):
        mat[r][c], mat[c][r] = mat[c][r], mat[r][c]
