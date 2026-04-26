import sys
input = sys.stdin.readline

# reverse
def r_bin(K):
    K = int(K)
    n = ''
    while K > 0:
        n += str(K%2)
        K //= 2
    return n

ans = 0
for _ in range(int(input())):
    x, K = map(int, input().split())
    d = dict()
    k = list(map(int, r_bin(K)))
    # print(k)
    mod = int(1e9)+7

    powers = [1]*30
    for i in range(1, 30):
        powers[i] = (powers[i-1]*x) % mod

    val = 0
    for i in range(len(k)):
        val = (val+k[i]*powers[i]) % mod
    ans += val

print(ans % mod)