import sys
input = sys.stdin.readline

num = int(input())
num_list = sorted([int(input()) for _ in range(num)])
for i in range(num):
    print(num_list[i])