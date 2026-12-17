n, m = map(int, input().split())
mat = []

for i in range(n):
    mat.append(list(map(int, input().split())))

count = 0

for i in range(n):
    for j in range(m):
        row_min = mat[i][0]
        for k in range(m):
            if mat[i][k] < row_min:
                row_min = mat[i][k]

        col_max = mat[0][j]
        for k in range(n):
            if mat[k][j] > col_max:
                col_max = mat[k][j]

        if mat[i][j] == row_min and mat[i][j] == col_max:
            count += 1

print(count)
