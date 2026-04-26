N = int(input())
ns = [0] + [int(input()) for _ in range(N)]
ans = []

def dfs(aset, bset, v, visited):
    if visited[v]:
        if sorted(aset) == sorted(bset):
            ans.extend(list(aset))
        return

    visited[v] = True
    aset.add(v)

    nv = ns[v]
    bset.add(nv)
    dfs(aset, bset, nv, visited)

for v in range(1, N+1):
    dfs(set(), set(), v, [False]*(N+1))

ans = set(ans)
print(len(ans))
print(*sorted(ans), sep='\n')