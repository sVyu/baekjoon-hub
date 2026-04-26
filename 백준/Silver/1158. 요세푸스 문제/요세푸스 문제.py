from collections import deque
n, k = map(int, input().split())

que = deque(i for i in range(1, n+1))
Josephus_list = []
count = 1

while que:
    if count % k == 0: Josephus_list.append(que.popleft())
    else: que.append(que.popleft())
    count += 1

print('<{0}>'.format(', '.join(map(str, Josephus_list))))