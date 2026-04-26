import sys
input = sys.stdin.readline

n_list = []
for _ in range(int(input())):
    n_list.append(int(input()))

print(*sorted(n_list), sep='\n')