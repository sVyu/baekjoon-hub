N, M = map(int, input().split())

ns = [0]*M
for i in range(M):
    ms = list(map(int, input().split()))[1:]
    for m in ms:
        ns[i] += (1 << (m-1))
# print(ns)

def zero_fill(s):
    return '0'*(M-len(s))+s

target = (2**N-1)
ans = 11
for k in range(1, 2**M):
    val = 0
    m = list(map(int, zero_fill(bin(k)[2:])))

    cnt = 0
    for i in range(M):
        if m[i]:
            val |= ns[i]
            cnt += 1

    if val == target:
        ans = min(ans, cnt)

print(ans if ans != 11 else -1)