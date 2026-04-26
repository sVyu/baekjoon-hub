import sys
input = sys.stdin.readline

for _ in range(int(input())):
    J, N = map(int, input().split())
    cnt = 0
    boxes = [list(map(int, input().split())) for _ in range(N)]
    boxes = sorted([boxes[i][0] * boxes[i][1] for i in range(N)], reverse=True)
    # print(boxes)

    for b in boxes:
        J -= b
        cnt += 1
        if J <= 0:
            break

    print(cnt)