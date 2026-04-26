X, Y = map(int, input().split())
bot, top = 0, X
Z = int(Y*100/X)
# Z = int(Y/X)
# print(Z)
ans = 0

if Z >= 99: print(-1)
else:
    while bot <= top:
        mid = (bot+top)//2
        # print("mid", mid)
        if int((Y+mid)*100/(X+mid)) != Z:
            # print(mid, Y+mid, X+mid, int((Y+mid)*100/(X+mid)))
            ans = mid
            top = mid -1
        else:
            bot = mid +1

    print(ans)