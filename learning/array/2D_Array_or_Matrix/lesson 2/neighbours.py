# Four directions
DIR4 = [
    (-1, 0),  # up
    (1, 0),   # down
    (0, -1),  # left
    (0, 1)    # right
]

for dr, dc in DIR4:
    nr = r + dr
    nc = c + dc
# dr = change in row.
# dc = change in column.
# nr = new row.
# nc = new column.


DIR8 = DIR4 + [(-1, -1), (-1, 1), (1, -1), (1, 1)]


def neighbours(mat, r, c, dirs=DIR4):
    m, n = len(mat), len(mat[0])

    for dr, dc in dirs:
        nr = r + dr
        nc = c + dc

        if 0 <= nr < m and 0 <= nc < n:
            print(mat[nr][nc])

mat = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
neighbours(mat, 1, 1)