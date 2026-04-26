now = list(map(int, input().split('-')))
N = int(input())
dates = [list(map(int, input().split('-'))) for _ in range(N)]
# print(now, dates)

ans = 0
for date in dates:
    if now[0] < date[0]: ans += 1
    elif now[0] == date[0]:
        if now[1] < date[1]: ans += 1
        elif now[1] == date[1] and now[2] <= date[2]: ans += 1
print(ans)