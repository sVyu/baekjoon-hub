import sys
input = sys.stdin.readline
from collections import deque

for _ in range(int(input())):
    cs = [list(input().rstrip()) for _ in range(3)]
    ns = list(map(int, input().split()))
    # print(cs, ns)

    q = deque([cs[0][i] for i in range(3)] + [cs[1][2]] + [cs[2][i] for i in range(2, -1, -1)] + [cs[1][0]])
    for _ in range(9):
        if q[0] == 'X':
            break
        else:
            q.append(q.popleft())
    # print(q)

    ans = []
    cnt = 0
    for a in q:
        if a == 'O':
            cnt += 1
        else:
            if cnt != 0:
                ans.append(cnt)
            cnt = 0

    if cnt != 0:
        ans.append(cnt)
    # print(ans)

    print(1 if sorted(ans) == ns[1:] else 0)