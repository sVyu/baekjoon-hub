import sys
input = sys.stdin.readline

# 0 ~ 30
attend_list = [0] * 31

for _ in range(28):
    attend_list[int(input())] += 1

for i in range(1, 31):
    if attend_list[i] == 0: print(i)