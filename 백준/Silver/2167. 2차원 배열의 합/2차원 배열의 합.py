import sys
input = sys.stdin.readline

n, m = map(int, input().split())
l_n = [list(map(int, input().split())) for _ in range(n)]

for _ in range(int(input())):
    i, j, x, y = map(int, input().split())
    total_sum = 0
    
    for i in range(i-1, x):
        total_sum += sum(l_n[i][j-1:y])
    
    print(total_sum)