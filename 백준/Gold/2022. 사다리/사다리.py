import math
x, y, c = map(float, input().split())
# print(x, y, c)

bot, top = 0, min(x, y)
target = 1/c
ans = -1
while (bot - top) <= -0.000001:
    # print(bot, top)
    mid = (bot+top)/2

    now_val = (1/math.sqrt(x**2-mid**2)) + (1/math.sqrt(y**2-mid**2))
    if now_val >= target:
        ans = mid
        top = mid
    else:
        bot = mid

print('{0:.3f}'.format(ans))