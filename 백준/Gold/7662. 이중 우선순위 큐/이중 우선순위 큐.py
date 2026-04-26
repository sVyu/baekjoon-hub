import sys
input = sys.stdin.readline
from heapq import heappop, heappush

for _ in range(int(input())):
    min_pq = []
    max_pq = []

    k = int(input())
    executed_kk = [False] * (k)

    for kk in range(k):
        cmd, n = map(str, input().rstrip().split())
        n = int(n)

        if cmd == 'I':
            heappush(min_pq, (n, kk))
            heappush(max_pq, (-n, kk))
        else:
            # print(executed_kk)
            if n == -1:
                while min_pq and executed_kk[min_pq[0][1]]:
                    heappop(min_pq)
                if min_pq:
                    executed_kk[heappop(min_pq)[1]] = True
            else:
                while max_pq and executed_kk[max_pq[0][1]]:
                    heappop(max_pq)
                if max_pq:
                    executed_kk[heappop(max_pq)[1]] = True
    
    while min_pq and executed_kk[min_pq[0][1]]: heappop(min_pq)
    while max_pq and executed_kk[max_pq[0][1]]: heappop(max_pq)
    print(f'{-max_pq[0][0]} {min_pq[0][0]}' if min_pq and max_pq else "EMPTY")