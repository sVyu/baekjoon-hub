import sys
from collections import deque

def solve():
    n, k = map(int, sys.stdin.readline().split())
    # print(n, k)
    que = deque([[n, 0]])
    check_graph = [0]*150001

    if n == k: print(0)
    else:
        while que:
            x, cnt = que.popleft()
            for nx in [x-1, x+1, x*2]:
                # print(nx)
                if nx == k :
                    print(cnt+1)
                    return
                elif nx < 0 or nx > 150000: continue
                else:
                    # print(nx)
                    if check_graph[nx] == 0:
                        check_graph[nx] = 1
                        que.append([nx, cnt+1])
                    else: continue

solve()