L, R = map(int, input().split())

L = list(str(L))
R = list(str(R))
# print(L,R)

if len(L) != len(R):
    print(0)
else:
    ans = 0
    for idx in range(len(L)):
        if L[idx] == R[idx]:
            if L[idx] == '8':
                ans += 1
        else:
            break
    print(ans)