n, m = map(int, input().split())
mat = []

for i in range(n):
    row = list(map(int, input().split()))
    mat.append(row)

for i in range(n):
    for j in range(m):
        print(mat[i][j], end=" ")
    print()
