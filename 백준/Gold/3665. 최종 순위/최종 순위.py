import sys
input = sys.stdin.readline
from collections import defaultdict, deque

def topology_sort(n, nums, news):
    cnt = [0]*(n+1)
    g = defaultdict(list)
    for i in range(n-1):
        for j in range(i+1, n):
            if tuple([nums[i], nums[j]]) in news or tuple([nums[j], nums[i]]) in news:
                cnt[nums[i]] += 1
                g[nums[j]].append(nums[i])
            else:
                cnt[nums[j]] += 1
                g[nums[i]].append(nums[j])

    # 위상정렬
    ans = []
    q = deque([v for v in range(1, n+1) if cnt[v] == 0])
    while q:
        v = q.popleft()
        ans.append(v)
        for next_v in g[v]:
            cnt[next_v] -= 1
            if cnt[next_v] == 0:
                q.append(next_v)

    print(*ans) if len(ans) == n else print("IMPOSSIBLE")

def solve():
    for _ in range(int(input())):
        n = int(input())
        nums = list(map(int, input().split()))
        m = int(input())
        news = set(tuple(map(int, input().split())) for _ in range(m))
        # print(news)

        topology_sort(n, nums, news)

solve()