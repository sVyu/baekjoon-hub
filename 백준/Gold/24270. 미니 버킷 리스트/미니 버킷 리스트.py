import sys
input = sys.stdin.readline
mod = int(1e9)+7

def f(n, k):
    val = 1
    for i in range(n, k, -1):
        val = (val*i) % mod
    return val

N, K = map(int, input().split())
rest = K - sum(list(map(int, input().split())))
print(f(N+rest, rest))