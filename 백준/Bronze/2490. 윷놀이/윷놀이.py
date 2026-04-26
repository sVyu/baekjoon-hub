import sys
input = sys.stdin.readline

for _ in range(3):
    yut_val = sum(map(int, input().split()))
    if yut_val == 4: print('E')
    elif yut_val == 3: print('A')
    elif yut_val == 2: print('B')
    elif yut_val == 1: print('C')
    else: print('D')