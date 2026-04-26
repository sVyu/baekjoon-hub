import sys
input = sys.stdin.readline

N, M = map(int, input().split())
box, remain_amount = 0, 0

if N != 0:
    box_list = list(map(int, input().split()))
    # print(box_list)

    for i in range(N):
        if remain_amount < box_list[i]:
            box += 1
            remain_amount = M - box_list[i]
        else:
            remain_amount -= box_list[i]
        # print(box, box_list[i], remain_amount)
print(box)