import sys
input = sys.stdin.readline
from collections import deque

def solve():
    N, M = map(int, input().split())
    who_knows_truth = list(map(int, input().split()))[1:]
    can_tell_truth = [True] * (N+1)
    # print(cant_tell_truth)

    # 누구랑 누가 만났었는지를 저장하는 g
    g = [set() for _ in range(N+1)]
    parties = [list(map(int, input().split())) for _ in range(M)]
    for party in parties:
        for i in range(1, party[0]):
            for j in range(i+1, party[0]+1):
                g[party[i]].add(party[j])
                g[party[j]].add(party[i])
                # print(i, j)
    # print(g)

    # 진실을 아는 사람들과 이어져 있으면 can_tell_truth[i] = False
    q = deque(who_knows_truth)
    visited = [False] * (N+1)

    while q:
        i = q.popleft()
        visited[i] = True
        can_tell_truth[i] = False

        for j in g[i]:
            if not visited[j]:
                visited[j] = True # 효율 개선
                q.append(j)
    # print(can_tell_truth)

    # 각 파티당 진실을 아는 사람이 1명도 없다면 ans += 1
    ans = 0
    for party in parties:
        pos = True
        for i in party[1:]:
            if not can_tell_truth[i]:
                pos = False
                break

        if pos:
            ans +=1

    print(ans)

solve()