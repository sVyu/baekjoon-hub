import sys
input = sys.stdin.readline

for _ in range(int(input())):
    A, B, C, p = map(int, input().split())
    cnt = 0

    for k in [A, B, C]:
        if k % p == 0:
            cnt += 1
    
    print(1 if cnt >= 2 else 0)