import sys
input = sys.stdin.readline

ans = 1001
for _ in range(int(input())):
    A, B = map(int, input().split())
    if A <= B:
        ans = min(ans, B)

print(ans if ans != 1001 else -1)