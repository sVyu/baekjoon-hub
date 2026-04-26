import sys
input = sys.stdin.readline

for _ in range(int(input())):
    p, m = map(int, input().split())
    # 0 ~ m
    seat_list = [0]*(m+1)
    for _ in range(p):
        seat_list[int(input())] += 1

    sum = 0
    for num in seat_list:
        if num > 1:
            sum += num-1
    print(sum)