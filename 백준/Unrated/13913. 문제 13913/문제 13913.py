import sys
sys.setrecursionlimit(int(1e6))

def btr(move_type, n):
    if move_type[n] != -1:
        if move_type[n] == 0:
            btr(move_type, n-1)
        elif move_type[n] == 1:
            btr(move_type, n+1)
        else: # 2
            btr(move_type, n//2)

    print(n, end=' ')

def solve():
    N, K = map(int, input().split())

    if N == K:
        print(0, N, sep='\n')
        return

    limit = int(1e5)
    visited = [False] * (limit+1)
    visited[N] = True
    move_type = [-1] * (limit+1)

    now_set = set({N})
    cnt = 1

    while now_set:
        # print(cnt, now_set)
        next_set = set()

        for v in now_set:
            if v+1 <= limit and not visited[v+1]:
                next_set.add(v+1)
                visited[v+1] = True
                move_type[v+1] = 0
            if v-1 >= 0 and not visited[v-1]:
                next_set.add(v-1)
                visited[v-1] = True
                move_type[v-1] = 1
            if v*2 <= limit and not visited[v*2]:
                next_set.add(v*2)
                visited[v*2] = True
                move_type[v*2] = 2

        if K in next_set:
            print(cnt)
            break

        now_set = next_set
        cnt += 1

    # print(move_type[:20])
    btr(move_type, K)

solve()