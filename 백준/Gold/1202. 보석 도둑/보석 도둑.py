import sys
input = sys.stdin.readline

from heapq import heappush, heappop

def solve():
    N, K = map(int, input().split())
    jewels = [list(map(int, input().split())) for _ in range(N)]
    jewels.sort(key=lambda x:(-x[0], -x[1]))
    # print(jewels)

    bags = sorted([int(input()) for _ in range(K)], reverse=True)
    # print(bags)

    # jewels_idx, bags_idx
    heap, bi = [], 0
    for ji in range(N):
        # 빈 가방에 보석을 넣을 수 있는 경우
        if (bi < K) and (jewels[ji][0] <= bags[bi]):
            # 보석에 대해 무게순 정렬을 했으므로 가격만 넣어서 비교
            # 이후 heap을 통해 비교해도 이전 보석보다 가벼운 보석이므로 무게 고려 안 해도 됨
            heappush(heap, jewels[ji][1])
            bi += 1

        # 현재 bi 인덱스의 가방에 못 넣는 경우
        # 더 이상 가방이 없거나 현재 순번의 가방에 보석을 못 넣는 경우
        else:
            # 보석을 넣어둔 기존 가방에서 가격 비교
            if heap and (heap[0] < jewels[ji][1]):
                heappop(heap)
                heappush(heap, jewels[ji][1])
        # print(heap)

    print(sum(heap))

solve()