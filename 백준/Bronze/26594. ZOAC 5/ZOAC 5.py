ss = list(input())
if len(ss) == 1: ans = 1
else:
    ans = 1
    for s in ss[1:]:
        if s == ss[0]:
            ans += 1
        else:
            break

print(ans)