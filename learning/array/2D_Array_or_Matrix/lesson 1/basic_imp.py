# How to create a matrix using python
m, n = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(m)]
print(f"rows: {m}\ncolumns: {n}")
print(f"matrix:\n {matrix}")


