n, m = map(int, input().split())
mat = []

for i in range(n):
    mat.append(list(map(int, input().split())))

for i in range(n):
    total = 0
    for j in range(m):
        total += mat[i][j]
    print("Row", i + 1, "sum:", total)

for j in range(m):
    total = 0
    for i in range(n):
        total += mat[i][j]
    print("Column", j + 1, "sum:", total)
