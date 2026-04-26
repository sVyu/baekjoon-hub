MW, MB = map(int, input().split())
TW, TB = map(int, input().split())
PW, PB = map(int, input().split())

DTW, DTB = min(MB, TW, PB), min(MW, TB, PW)
print(DTW*2 if DTW==DTB else min(DTW,DTB)*2+1)