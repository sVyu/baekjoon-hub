B, C, D = map(int, input().split())

bs = sorted(list(map(int, input().split())))
cs = sorted(list(map(int, input().split())))
ds = sorted(list(map(int, input().split())))

ans = sum(bs)+sum(cs)+sum(ds)
print(ans)

k = min(B, C, D)
ans -= 0.1*(sum(bs[-k:])+sum(cs[-k:])+sum(ds[-k:]))
print(int(ans))