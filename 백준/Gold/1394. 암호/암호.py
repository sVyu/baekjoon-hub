cs = list(input())
ts = list(input())
C, T = len(cs), len(ts)
mod = 900528

# powers
pws = [1]*T
for i in range(1, T):
    pws[i] = (pws[i-1]*C) % mod

# 앞에 몇 개의 알파벳이 있는지
d = dict()
for i in range(C):
    d[cs[i]] = i
# print(d)

# 총 길이(T)보다 자리수가 적은 경우
ans = 1
for i in range(1, T):
    ans = (ans + pws[i]) % mod
# print(ans)

# 총 길이 맞춘 이후 각 알파벳이 올 때까지 횟수 plus
for i in range(T):
    t = ts[i]
    ans = (ans + d[t]*pws[T-1-i]) % mod

print(ans)