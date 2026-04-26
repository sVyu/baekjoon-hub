ss = list(input())
mod = int(1e9)+9
pre = ''
ans = 1

for s in ss:
    tmp = 0
    if s == 'c':    tmp = 26
    elif 'd':       tmp = 10

    if pre == s:
        tmp -= 1

    ans = (ans * tmp) % mod
    pre = s

print(ans)