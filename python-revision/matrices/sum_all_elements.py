n, m = map(int, input().split())
mat = []

for i in range(n):
    mat.append(list(map(int, input().split())))

total = 0
for i in range(n):
    for j in range(m):
        total += mat[i][j]

print(total)
