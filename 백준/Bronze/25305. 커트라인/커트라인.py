import sys
input = sys.stdin.readline

n, k = map(int, input().split())
num_list = sorted(list(map(int, input().split())), reverse=True)
print(num_list[k-1])