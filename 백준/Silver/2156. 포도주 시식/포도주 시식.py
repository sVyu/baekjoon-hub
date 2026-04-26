import sys
input = sys.stdin.readline

n = int(input())
dp_list = [0] * (n+1)
wine_list = [int(input()) for _ in range(n)]
wine_list.insert(0, 0)

# 1 <= n <= 10000
dp_list[1] = wine_list[1]
if n >= 2:
    dp_list[2] = wine_list[2] + dp_list[1]

for i in range(3, n+1):
    dp_list[i] = max(dp_list[i-1], (dp_list[i-2] + wine_list[i]),\
                     (dp_list[i-3] + wine_list[i-1] + wine_list[i]))

print(dp_list[n])