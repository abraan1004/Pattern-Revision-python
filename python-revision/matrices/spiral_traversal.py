n, m = map(int, input().split())
mat = []

for i in range(n):
    mat.append(list(map(int, input().split())))

top = 0
bottom = n - 1
left = 0
right = m - 1

while top <= bottom and left <= right:
    for j in range(left, right + 1):
        print(mat[top][j], end=" ")
    top += 1

    for i in range(top, bottom + 1):
        print(mat[i][right], end=" ")
    right -= 1

    if top <= bottom:
        for j in range(right, left - 1, -1):
            print(mat[bottom][j], end=" ")
        bottom -= 1

    if left <= right:
        for i in range(bottom, top - 1, -1):
            print(mat[i][left], end=" ")
        left += 1
