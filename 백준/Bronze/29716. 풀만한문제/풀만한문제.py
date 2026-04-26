J, N = map(int, input().split())

cnt = 0
for _ in range(N):
    s = list(input())
    # print(s)

    now = 0
    for a in s:
        ord_a = ord(a)
        if 65 <= ord_a <= 90:
            now += 4
        elif (97 <= ord_a <= 122) or (48 <= ord_a <= 57):
            now += 2
        else:
            now += 1
    # print(now)

    if now <= J:
        cnt += 1

print(cnt)