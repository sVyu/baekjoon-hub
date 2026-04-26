import sys
input = sys.stdin.readline

for _ in range(int(input())):
    score_list = sorted(list(map(int, input().split())))
    if score_list[3] - score_list[1] >= 4: print("KIN")
    else: print(sum(score_list[1:4]))