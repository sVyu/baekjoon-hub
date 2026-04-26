N = int(input())
n = list(map(int, input().split()))

ans = 0
if N == 1:
    ans = n[0]
else:
    while sum(n) != 0:
        n = sorted(n, reverse = True)
        if n[1] == 0:
            ans += n[0]
            break
        else:
            min_val = min(n[0], n[1])
            ans += min_val
            n[0] -= min_val
            n[1] -= min_val

print(ans if ans <= 1440 else -1)