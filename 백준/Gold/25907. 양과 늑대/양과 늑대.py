import sys
input = sys.stdin.readline

N = int(input())
bot, top = 1, N
ans = 0
while bot <= top:
    mid = (bot+top)//2
    print("?", mid)
    sys.stdout.flush()

    returned_val = int(input())
    if mid == 2*returned_val:
        ans = mid
        break
    elif mid < 2*returned_val:
        bot = mid+1
    else: # mid > 2*returned_val
        top = mid-1

print("!", ans)