N = int(input())
mod = int(1e9)
now, len_now = 1, 1
ans = []

for k in range(1, int(1e5)):
    now *= k

    str_now = str(now)
    if len(str_now) <= 8:
        len_now = len(str_now)
    else:
        len_now += len(str_now[8:])

    now = int(str_now[:8])

    # ans
    if len_now > N:
        break
    else:
        if len_now == N:
            ans.append(k)

if ans:
    print(len(ans))
    print(*ans)
else:
    print("NO")