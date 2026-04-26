import sys
input = sys.stdin.readline

for _ in range(int(input())):
    m = int(input())
    str = bin(m)[2:][::-1]

    cnt = 0
    idxs = []
    for i in range(len(str)):
        if str[i] == "1":
            idxs.append(i)
            cnt += 1
    # print(cnt, idxs)

    print(*idxs) if cnt == 2 else print(*([idxs[0] - 1] * 2))