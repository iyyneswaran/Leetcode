# row wise traversal
matrix = [[1, 2], [3, 4]]
m = len(matrix)
n = len(matrix[0])

# for loop
for r in range(m):
    for c in range(n):
        print(matrix[r][c])

# list comprehension 
result = [matrix[r][c] for r in range(m) for c in range(n)]
print(result)


# Column wise traversal 
for c in range(n):
    for r in range(m):
        print(matrix[r][c])

print([matrix[r][c] for c in range(n) for r in range(m)])


# Row sums
row_sums = []
for row in matrix:
    row_sums.append(sum(row))
print(row_sums)

# list comprehension
print([sum(row) for row in matrix])


# Column sums
col_sums = []
for c in range(n):
    total = 0
    for r in range(m):
        total += matrix[r][c]
print(col_sums)

# A python shortcut - zip(*matrix)
print(sum(col) for col in zip(*matrix))

# snake traversal: Zig-Zag => even rows - left to right and odd rows - right to left
def snake(matrix: list[int]) -> list:
    out = []
    for i, row in enumerate(matrix):
        if i % 2 == 0:
            out.extend(row)
        else:
            out.extend(row[::-1])
    return out
print(snake(matrix))