import sys
input = sys.stdin.readline
from collections import defaultdict

n, m = map(int, input().split())
g = defaultdict(list)

for _ in range(m):
    a, b = map(int, input().split())
    g[a].append(b)
    g[b].append(a)

def f(n):
    val = 1
    for x in range(n, 0, -1):
        val *= x
    return val

def c(n, k):
    return f(n)//(f(k)*f(n-k))

ans = 0
mod = int(1e9)+7
for v in range(1, n+1):
    n = len(g[v])
    if n >= 3:
        ans = (ans + c(n, 3)) % mod

print(ans)