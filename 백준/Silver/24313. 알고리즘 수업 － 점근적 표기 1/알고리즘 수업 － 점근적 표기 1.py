a1, a0 = map(int, input().split())
c = int(input())
n0 = int(input())

if c >= a1:
    print(1) if a0 <= n0*(c-a1) else print(0)
else:
    print(0)