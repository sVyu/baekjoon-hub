import sys
input = sys.stdin.readline
from heapq import heappush, heappop

n = int(input())
lines = [sorted(list(map(int, input().split()))) for _ in range(n)]
d = int(input())
lines = sorted([line for line in lines if (line[1]-line[0]) <= d])
len_lines = len(lines)
# print(lines)

# starts
ss = sorted(set([line[0] for line in lines]))
len_ss = len(ss)
line_idx = 0
max_cnt, cnt = 0, 0
wait_heap = []

line_cnts = dict()
for s, _ in lines:
    if s not in line_cnts:
        line_cnts[s] = 1
    else: 
        line_cnts[s] += 1

s_idx = 0
while s_idx < len_ss:
    v = ss[s_idx]
    s, e = v, v+d

    if s_idx > 0:
        cnt -= line_cnts[ss[s_idx-1]]
    while wait_heap and wait_heap[0] <= e:
        heappop(wait_heap)
        cnt += 1

    while line_idx < len_lines:
        line = lines[line_idx]
        if line[0] >= e: break
        # fully overlapped
        if line[1] <= e:
            cnt += 1
        # partially overlapped
        else:
            heappush(wait_heap, line[1])
        line_idx += 1

    max_cnt = max(max_cnt, cnt)
    s_idx += 1

print(max_cnt)