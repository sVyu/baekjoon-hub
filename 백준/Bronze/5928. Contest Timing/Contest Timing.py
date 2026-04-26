D, H, M = map(int, input().split())
ans = (D-11)*1440 + (H-11)*60 + (M-11)
print(ans if ans >= 0 else -1)