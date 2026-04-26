import sys
from collections import deque
input = sys.stdin.readline

N = int(input())
que = deque([i for i in range(N)])
num_list = [0] * N

num = 1
while que:
    for _ in range(num):
        que.append(que.popleft())
    # print(que, num)
    num_list[que.popleft()] = num
    # print(num_list)
    num += 1

print(*num_list)