S = list(input())
mod = int(1e9+7)
ans, val = 0, 1

for s in S:
    if s == 'O':
        ans = (ans + val) % mod
    # val *= 2
    val = (val*2) % mod
print(ans)