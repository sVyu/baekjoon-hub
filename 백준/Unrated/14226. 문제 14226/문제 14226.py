from collections import deque

def solve():
    S = int(input())
    q = deque([[1, 0]])
    na_set = set()
    cnt = 0

    while q:
        for _ in range(len(q)):
            n, a = q.popleft()
            if n == S:
                print(cnt)
                return

            if tuple([n, n]) not in na_set:
                na_set.add(tuple([n, n]))
                q.append([n, n])
            if tuple([n+a, a]) not in na_set:
                na_set.add(tuple([n+a, a]))
                q.append([n+a, a])

            if n >= 2 and tuple([n-1, 0]) not in na_set:
                na_set.add(tuple([n-1, 0]))
                q.append([n-1, 0])

        cnt += 1
        # print(q, cnt)

solve()