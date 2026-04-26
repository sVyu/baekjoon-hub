import sys
input = sys.stdin.readline

num = int(input())
num_list = [0] * 10001

for _ in range(num):
    num_list[int(input())] += 1

# 0부터 10000까지
for i in range(10001):
    if num_list[i] != 0:
        for j in range(num_list[i]):
            print(i)