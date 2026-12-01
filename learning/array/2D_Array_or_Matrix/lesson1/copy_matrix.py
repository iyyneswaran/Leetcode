# How to create a matrix using python
m, n = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(m)]
print(f"rows: {m}\ncolumns: {n}")
print(f"matrix:\n {matrix}")


# normal method
copy_matrix = [row[:] for row in matrix]
print(f"\nCopy matrix:\n{copy_matrix}")

# using library
import copy
new_matrix = copy.deepcopy(matrix)
print(f"\nNew matrix:\n{new_matrix}")