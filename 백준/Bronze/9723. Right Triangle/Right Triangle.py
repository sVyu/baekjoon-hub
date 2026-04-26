import sys
input = sys.stdin.readline

for i in range(1, int(input())+1):
    print(f'Case #{i}: ', end='')
    a, b, c = sorted(list(map(int, input().split())))
    if (a**2 + b**2) == (c**2):
        print("YES")
    else:
        print("NO")