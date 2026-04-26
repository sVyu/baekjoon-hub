from collections import deque

que = deque([i for i in range(1, int(input())+1)])
while que:
    print(que.popleft(), end=' ')
    if que:
        que.append(que.popleft())