n = int(input())
mat = []

for i in range(n):
    mat.append(list(map(int, input().split())))

main_sum = 0
secondary_sum = 0

for i in range(n):
    main_sum += mat[i][i]
    secondary_sum += mat[i][n - 1 - i]

print("Main diagonal:", main_sum)
print("Secondary diagonal:", secondary_sum)
