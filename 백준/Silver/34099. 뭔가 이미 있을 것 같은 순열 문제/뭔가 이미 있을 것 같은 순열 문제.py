import sys
input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    if(k != 1):
        print(*[i for i in range(1, n+1)])
    else:
        if(n <= 3):
            print(-1)
        else:
            print(*[2*i for i in range(1, (n//2)+1)], end=' ')
            print(*[2*i+1 for i in range((n+1)//2)])