import sys
input = sys.stdin.readline
from queue import PriorityQueue
# from collections import defaultdict
from collections import deque

N, M, K = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(N)]
water = [[5]*N for _ in range(N)]
# 우선순위 큐(어린 나무부터), tree_to_water(여름)
# tree = [[PriorityQueue() for _ in range(N)] for _ in range(N)]
tree = [[deque() for _ in range(N)] for _ in range(N)]
inc_xy = [[p_x, p_y] for p_x in [-1, 0, 1] for p_y in [-1, 0, 1] if not (p_x == 0 and p_y == 0)]

for _ in range(M):
    x, y, z = map(int, input().split())
    # tree[x-1][y-1].put(z)
    tree[x-1][y-1].append(z)
for x in range(N):
    for y in range(N):
        tree[x][y] = deque(sorted(tree[x][y]))
        # print(tree[x-1][y-1].queue, end = ' ')
#     print()

# K년 후
for _ in range(K):
    # breeding_dict = defaultdict(int)
    breeding_dict = dict()

    # 봄, 여름까지
    for x in range(N):
        for y in range(N):
            # que = PriorityQueue()
            que = deque()
            tree_to_water = 0

            # if tree[x][y]:
            #     tree[x][y] = deque(sorted(tree[x][y]))

            while tree[x][y]:
                # print("haha")
                tree_age = tree[x][y].popleft()
                if water[x][y] >= tree_age:
                    water[x][y] -= tree_age
                    # 1살 추가
                    tree_age += 1
                    # 가을용
                    if tree_age % 5 == 0:
                        tuple_xy = tuple([x, y])
                        if tuple_xy not in breeding_dict:
                            breeding_dict[tuple_xy] = 1
                        else:
                            breeding_dict[tuple_xy] += 1
                    que.append(tree_age)
                else:
                    tree_to_water += tree_age//2

            tree[x][y] = que
            # print(x, y, que.queue, end = ' ')
            water[x][y] += tree_to_water
    #     print()
    # print()

    # 가을
    for x, y in breeding_dict:
        # print(x, y)
        for p_x, p_y in inc_xy:
            nx, ny = x + p_x, y + p_y
            if 0 <= nx < N and 0 <= ny < N:
                # print("num", breeding_dict[tuple([x, y])])
                for _ in range(breeding_dict[tuple([x, y])]):
                #     tree[nx][ny].put(1)
                    tree[nx][ny].appendleft(1)
                # tree[nx][ny].extend([1 for _ in range(breeding_dict[tuple([x, y])])])

    # 겨울
    for x in range(N):
        for y in range(N):
            water[x][y] += A[x][y]

ans = 0
for x in range(N):
    for y in range(N):
        # print(tree[x][y].qsize(), end = ' ')
        ans += len(tree[x][y])
    # print()
print(ans)