n, m = map(int, input().split())
mat = []

for i in range(n):
    mat.append(list(map(int, input().split())))

for j in range(m):
    for i in range(n):
        print(mat[i][j], end=" ")
    print()
