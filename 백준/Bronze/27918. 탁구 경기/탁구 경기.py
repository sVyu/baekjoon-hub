import sys
input = sys.stdin.readline

N = int(input())
D, P = 0, 0

for _ in range(N):
    c = input().rstrip()
    if c == 'D': D += 1
    else: P += 1

    if abs(D-P) >= 2:
        break

print(f'{D}:{P}')