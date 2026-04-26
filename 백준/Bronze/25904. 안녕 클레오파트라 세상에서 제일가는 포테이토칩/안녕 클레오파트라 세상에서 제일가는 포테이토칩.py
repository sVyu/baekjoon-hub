N, X = map(int, input().split())
T_list = list(map(int, input().split()))
idx = 0

while True:
    if T_list[idx] < X:
        print(idx+1)
        break
    X += 1
    idx = (idx+1) % N