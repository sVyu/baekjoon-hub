import sys
input = sys.stdin.readline

num = int(input())
num_list = [list(map(int, input().split())) for _ in range(num)]
num_list = sorted(num_list, key=lambda x:(x[0], x[1]))

for i in range(num):
    print(num_list[i][0], num_list[i][1])