import sys
input = sys.stdin.readline
from collections import defaultdict, deque

N = int(input())
case_num = 1

while N > 0:
    g = defaultdict(list)
    names, visited = set(), set()
    for _ in range(N):
        a, b = input().split()
        g[a].append(b)
        names.add(a)

    ans = 0
    for name in names:
        if name not in visited:
            ans += 1
            visited.add(name)
            q = deque([name])

            while q:
                v = q.popleft()
                for u in g[v]:
                    if u not in visited:
                        visited.add(u)
                        q.append(u)

    print(case_num, ans)
    N = int(input())
    case_num += 1