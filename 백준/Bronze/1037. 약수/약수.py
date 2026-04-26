import sys
input = sys.stdin.readline

n = int(input())
num_list = sorted(list(map(int, input().split())))
print(num_list[0] * num_list[n -1])