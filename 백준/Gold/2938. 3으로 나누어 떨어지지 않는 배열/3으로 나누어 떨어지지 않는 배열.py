N = int(input())
ns = list(map(int, input().split()))

rs = [[] for _ in range(3)]
for n in ns:
    if n % 3 == 0:
        rs[0].append(n)
    elif n % 3 == 1:
        rs[1].append(n)
    else:
        rs[2].append(n)
# print(rs)

len_rs = [len(rs[i]) for i in range(3)]
if len_rs[0] == 0:
    if len_rs[1] == 0:
        print(*rs[2])
    elif len_rs[2] == 0:
        print(*rs[1])
    else:
        print(-1)
elif (sum(len_rs[1:])+1) >= len_rs[0]:
    # k = min(len_rs[1], len_rs[0]-1)

    for _ in range(len_rs[1]-len_rs[0]+1):
        print(rs[1].pop(), end=' ')

    for _ in range(len_rs[0]-1):
        print(rs[0].pop(), end=' ')
        if rs[1]:
            print(rs[1].pop(), end=' ')
        else:
            print(rs[2].pop(), end=' ')

    print(rs[0].pop(), end=' ')
    while rs[2]:
        print(rs[2].pop(), end=' ')
else:
    print(-1)