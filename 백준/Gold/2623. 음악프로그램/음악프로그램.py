import sys
input = sys.stdin.readline
from collections import defaultdict, deque

def solve():
    N, M = map(int, input().split())

    g = defaultdict(list)
    cnt = [0]*(N+1)
    for _ in range(M):
        nums = list(map(int, input().split()))
        for k in range(1, nums[0]):
            g[nums[k]].append(nums[k+1])
            cnt[nums[k+1]] +=1
    # print(g)
    # print(cnt)

    q = deque()
    for idx in range(1, N+1):
        if cnt[idx] == 0:
            q.append(idx)

    ans = []
    while q:
        v = q.popleft()
        ans.append(v)
        # print(v, ans)

        for u in g[v]:
            cnt[u] -= 1
            if cnt[u] == 0:
                q.append(u)

    print(*ans if len(ans) == N else [0], sep='\n')

solve()