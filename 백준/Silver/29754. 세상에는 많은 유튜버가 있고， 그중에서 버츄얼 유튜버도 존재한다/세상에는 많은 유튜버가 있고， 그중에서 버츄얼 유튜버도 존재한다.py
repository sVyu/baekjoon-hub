import sys
input = sys.stdin.readline

N, M = map(int, input().split())
broads = [list(input().rstrip().split()) for _ in range(N)]

names = set(broads[i][0] for i in range(N))
# print(names)
times = dict()
checks = dict()
for name in names:
    times[name] = [0]*(M//7)
    checks[name] = [0]*(M//7)

# print(times)

def cal_time(s):
    sh, sm = map(int, s.split(':'))
    return sh*60+sm

for name, day, s, e in broads:
    times[name][(int(day)-1)//7] += cal_time(e)-cal_time(s)
    checks[name][(int(day)-1)//7] += 1
# print(times.items())
# print(checks.items())

ans = []
for name in names:
    pos = True

    for i in range(M//7):
        if times[name][i] < 3600 or checks[name][i] < 5:
            pos = False
            break

    if pos:
        ans.append(name)

# print(ans)

if ans:
    print(*sorted(ans), sep='\n')
else:
    print(-1)