import sys

num = int(sys.stdin.readline().rstrip())
for _ in range(num):
    num_list = list(map(int, sys.stdin.readline().rstrip().split()))
    print(sum(num_list))