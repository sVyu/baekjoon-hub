import sys
input = sys.stdin.readline

n_list = []
for _ in range(5):
    n_list.append(int(input()))

print(sum(n_list)//5, sorted(n_list)[2], sep='\n')