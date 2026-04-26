import sys
input = sys.stdin.readline

n = int(input())
score_list = [int(input()) for _ in range(n)]
score_list.insert(0, 0)
# print(score_list)
dp_list = [[0]*(n+1) for _ in range(3)]
# print(dp_list)

# from 1 to n
for i in range(1, n+1):
    dp_list[0][i] = dp_list[2][i-1] + score_list[i]
    dp_list[1][i] = dp_list[0][i-1] + score_list[i]
    dp_list[2][i] = max(dp_list[0][i-1], dp_list[1][i-1])

# for y in range(3):
#     print(dp_list[y])

print(max(dp_list[0][n], dp_list[1][n]))