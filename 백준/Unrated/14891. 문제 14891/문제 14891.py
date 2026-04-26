import sys
input = sys.stdin.readline
from collections import deque

# N극 : 0, S극 : 1
wheel = [list(map(int, str(input().rstrip()))) for _ in range(4)]
# print(wheel)
wheel_d = [0, 0, 0, 0]

que = deque()

for _ in range(int(input())):
    num, di = map(int, input().split())
    num -= 1

    visited = [False] * 4
    visited[num] = True
    que.append([num, (-1)*di])
    que_update = [0, 0, 0, 0]

    # 어딜 돌려야하는지 체크 -> que
    while que:
        n, di = que.popleft()
        que_update[n] = di

        for plus_val in [1, -1]:
            nn = n + plus_val
            if 0 <= nn < 4 and not visited[nn]:
                if plus_val == 1:
                    # 같은 극인 경우,
                    if wheel[n][(wheel_d[n]+2)%8] == wheel[nn][(wheel_d[nn]+6)%8]:
                        continue
                    # 다른 극인 경우
                    else:
                        visited[nn] = True
                        que.append([nn, (-1)*di])
                else: # plus_val == -1:
                    if wheel[n][(wheel_d[n]+6)%8] == wheel[nn][(wheel_d[nn]+2)%8]:
                        continue
                    # 다른 극인 경우
                    else:
                        visited[nn] = True
                        que.append([nn, (-1)*di])

    # 하나씩 돌려서 확인
    # print(que_update)
    for x in range(4):
        wheel_d[x] += que_update[x]
    # print(wheel_d)

ans = 0
plus_val = 1
for x in range(4):
    if wheel[x][wheel_d[x]%8] == 1:
        ans += plus_val
    plus_val *= 2

print(ans)