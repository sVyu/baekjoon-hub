from collections import deque

LIMIT = int(4e6+1)
cnts = [0]*LIMIT
cnts[1] = cnt = 0
q = deque([1])

while q:
    cnt += 1
    for _ in range(len(q)):
        n = q.popleft()
        if n*2 <= LIMIT and not cnts[n*2]:
            cnts[n*2] = cnt
            q.append(n*2)
        if n > 2 and not cnts[n-1]:
            cnts[n-1] = cnt
            q.append(n-1)

for _ in range(int(input())):
    k = int(input())
    print(cnts[k])