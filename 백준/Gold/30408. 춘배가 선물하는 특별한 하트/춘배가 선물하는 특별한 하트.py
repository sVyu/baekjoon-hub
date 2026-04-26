from collections import deque

M, N = map(int, input().split())
nset = set({M})
q = deque([M])

while q:
    n = q.popleft()
    if n % 2 == 0:
        nn = n//2
        if nn not in nset:
            nset.add(nn)
            q.append(nn)
    else:
        a, b = (n-1)//2, (n+1)//2
        for nn in [a, b]:
            if nn not in nset:
                nset.add(nn)
                q.append(nn)

print('YES' if N in nset else 'NO')