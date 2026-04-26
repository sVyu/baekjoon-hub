from collections import deque

N, M = map(int, input().split())
ns = list(map(int, input().split()))
ans = 0
q = deque([i for i in range(1, N+1)])
for n in ns:
    idx_front = q.index(n)
    idx_back = len(q)-1-idx_front

    if idx_front < (idx_back+1):
        for _ in range(idx_front):
            ans += 1
            q.append(q.popleft())
    else:
        for _ in range(idx_back+1):
            ans += 1
            q.appendleft(q.pop())
    q.popleft()

print(ans)