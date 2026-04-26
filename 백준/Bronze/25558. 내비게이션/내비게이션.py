import sys
input = sys.stdin.readline

num = int(input())
sx, sy, ex, ey = map(int, input().split())
idx, min_dist = 0, sys.maxsize

for i in range(1, num+1):
    pre_x, pre_y = sx, sy
    total_dist = 0
    for _ in range(int(input())):
        next_x, next_y = map(int, input().split())
        total_dist += abs(pre_x - next_x) + abs(pre_y - next_y)
        pre_x, pre_y = next_x, next_y
        # print("test", total_dist, pre_x, next_x, pre_y, next_y)
    total_dist += abs(pre_x - ex) + abs(pre_y - ey)
    # print("haha", total_dist, i)

    if min_dist > total_dist:
        min_dist = total_dist
        idx = i

print(idx)