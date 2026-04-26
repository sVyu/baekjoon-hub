import math
import sys
sys.setrecursionlimit(int(1e5))

N = int(input())
ans = [0]*N

def check_prime(n):
    if n == 1: return False
    elif n == 2: return True
    elif n % 2 == 0: return False
    else:
        for div in range(3, math.isqrt(n)+1):
            if n % div == 0:
                return False
        return True

def btr(idx, sums, used):
    for i in range(1, N+1):
        if not used[i] and not check_prime(sums+i):
            used[i] = True
            ans[idx] = i
            # print(*ans)
            if idx < N-1:
                if btr(idx+1, sums+i, used) != -1:
                    return ans
            else:
                return ans
            used[i] = False
            ans[idx] = 0
    return -1

def solve():
    used = [False]*(N+1)
    if btr(0, 0, used) != -1:
        print("YES")
        print(*ans)
    else:
        print("NO")

solve()