def transpose(mat):
    m, n = len(mat), len(mat[0])

    result = [[0] * m for _ in range(n)]

    for r in range(m):
        for c in range(n):
            result[c][r] = mat[r][c]

    return result

mat = [
    [1, 2, 3],
    [4, 5, 6]
]

print(transpose(mat))

# zip(*mat) 
print([list(col) for col in zip(*mat)])