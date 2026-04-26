ans = 1
for _ in range(int(input())):
    X, Y = map(int, input().split())
    if X == ans:
        ans = Y
    elif Y == ans:
        ans = X

print(ans)