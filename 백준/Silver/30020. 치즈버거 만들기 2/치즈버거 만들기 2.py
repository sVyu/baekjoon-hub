A, B = map(int, input().split())

def ss(n):
    s = "a"
    for _ in range(n):
        s += "ba"
    return s

if A > 2*B:
    print("NO")
else:
    cnt = 0
    t = -1 if A < 2*B else 0
    ans = []

    if A < 2*B:
        for n in range(1, B+1):
            if (A-n-1) == 2*(B-n):
                t = n
                break
        # print("t", t)
        cnt += 1
        ans.append(ss(t))
        A -= n-1
        B -= n

    if A:
        cnt += B
        for _ in range(B):
            ans.append(ss(1))

    # print(cnt)
    # print(ans)

    if t >= 0:
        print("YES")
        print(cnt)
        print(*ans, sep='\n')
    else:
        print("NO")