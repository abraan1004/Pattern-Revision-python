n, m = map(int, input().split())
mat = []

for i in range(n):
    mat.append(list(map(int, input().split())))

minimum = mat[0][0]
maximum = mat[0][0]

for i in range(n):
    for j in range(m):
        if mat[i][j] < minimum:
            minimum = mat[i][j]
        if mat[i][j] > maximum:
            maximum = mat[i][j]

print("Minimum:", minimum)
print("Maximum:", maximum)
