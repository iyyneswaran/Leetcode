matrix = [[1, 2], [3, 4]]
n = 2
m = 2

# Diagonal elements
for i in range(n):
    print(matrix[i][i])

# Anti-diagonal elements
for i in range(n):
    print(matrix[i][n - 1 - i])