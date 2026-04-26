import sys
input = sys.stdin.readline

def d(s1, s2):
    n = 0
    for k in range(4):
        if s1[k] != s2[k]:
            n +=1
    return n

def solve():
    for _ in range(int(input())):
        N = int(input())
        # mbtis
        ms = list(map(str, input().split()))
        # print(ms)
        if N >= 33: # 16*2+1
            print(0)
        else:
            ans = 12
            for i in range(N-2):
                for j in range(i+1, N-1):
                    for k in range(j+1, N):
                        # print(i, j, k)
                        ans = min(ans, d(ms[i], ms[j]) + d(ms[j], ms[k])+ d(ms[k], ms[i]))
            print(ans)

solve()