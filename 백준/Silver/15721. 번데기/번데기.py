A = int(input())
T = int(input())
t = int(input())

cnt, i, n = 0, 0, 1
while True:
    for c in '0101'+'0'*(n+1)+'1'*(n+1):
        if int(c) == t:
            cnt += 1
            if cnt == T:
                print(i % A)
                exit()
        i += 1
    n += 1