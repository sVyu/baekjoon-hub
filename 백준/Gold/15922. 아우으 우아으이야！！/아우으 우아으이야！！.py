import sys
input = sys.stdin.readline

N = int(input())
lines = [list(map(int, input().split())) for _ in range(N)]
lines.sort(key=lambda x:(x[0]))
# print(lines)

ans = 0
# pre, now
pl, pr = lines[0]
for nl, nr in lines[1:]:
    if pr < nl:
        ans += pr-pl
        pl = nl

    if pr < nr:
        pr = nr

ans += pr-pl
print(ans)