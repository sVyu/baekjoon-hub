N = int(input())
for _ in range(N):
    lt, wt, le, we = map(int, input().split())
    val = lt*wt - le*we
    if val > 0:
        print("TelecomParisTech")
    elif val < 0:
        print("Eurecom")
    else:
        print("Tie")