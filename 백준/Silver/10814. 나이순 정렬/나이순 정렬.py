import sys
input = sys.stdin.readline

num = int(input())
num_list = [list(map(str, input().split())) for _ in range(num)]
# print(num_list)

for i in range(num):
    num_list[i][0] = int(num_list[i][0])

for i in sorted(num_list, key=lambda x:x[0]):
    print(*i)