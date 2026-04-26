A, B = map(int, input().split())
cnt = 0

while B > A:
    units_B = B % 10
    if(units_B % 2 == 0):
        B //= 2
        cnt += 1
    elif(units_B == 1):
        B //= 10
        cnt += 1
    else:   # 끝자리가 2의 배수나 1이 아닌 경우
        # print(B)
        break

if(B == A): print(cnt + 1)
else: print(-1)