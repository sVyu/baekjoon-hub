from collections import deque

def solve():
    N, K = map(int, input().split())
    INF = int(1e5)
    visited = [2*INF] * (INF+1)

    if N >= K:
        print(N-K)
        return

    q = deque([[N, 0]])
    while q:
        v, sec = q.popleft()
        # print(v, sec)
        if v == K:
            print(sec)
            return

        # v*2를 먼저 처리해주어야 한다
        if v*2 <= INF and sec < visited[v*2]:
            q.appendleft([v*2, sec])
            visited[v*2] = sec
        
        sec += 1
        if v+1 <= INF and sec < visited[v+1]:
            q.append([v+1, sec])
            visited[v+1] = sec
        if v-1 >= 0 and sec < visited[v-1]:
            q.append([v-1, sec])
            visited[v-1] = sec

solve()