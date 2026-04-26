import sys
input = sys.stdin.readline

def solve():
    n, m, k = map(int, input().split())
    # print(n, m, k)

    if((n >= 2) and (m >= 2)):
        print(-1)
        return

    if(k <= 0):
        if(n == 1 and m == 1):      print(0)
        elif(n == 2 and m == 1):    print('0\n0')
        elif(n == 1 and m == 2):    print('0 0')
        else:                       print(-1)
        return

    ans = []
    val = 0
    for i in range(n*m):
        ans.append(val)
        val += (k if i%2 else 1)

    print(*ans, sep='\n' if n>1 else ' ')

solve()