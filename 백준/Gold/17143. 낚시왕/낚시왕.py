import sys
input = sys.stdin.readline

R, C, M = map(int, input().split())
board = [[0]*C for _ in range(R)]

# shark = [[[0, 0, 0] for _ in range(C)] for _ in range(R)]
shark = dict()

dd = [[], [-1, 0], [1, 0], [0, 1], [0, -1]]
for _ in range(M):
    r, c, s, d, z = map(int, input().split())
    # shark[r-1][c-1] = [s, d, z]
    if d in [1, 2]:
        shark[tuple([r-1, c-1])] = [s%(2*(R-1)), d, z]
    else:
        shark[tuple([r-1, c-1])] = [s%(2*(C-1)), d, z]
# print(shark)

# for x in range(R):
#     print(shark[x])
# print()

fishman_y = -1
ans = 0
for _ in range(C):
    # 1칸 이동해서 가장 가까운 상어 한 마리 낚시
    fishman_y += 1
    for x in range(R):
        target = tuple([x, fishman_y])
        # print("target", target)
        if target in shark:
            # print("get", target, shark[target])
            ans += shark[target][2]
            del(shark[target])
            break
    # print(shark)

    # 상어 이동
    new_shark = dict()
    for x, y in shark:
        # print(x, y)
        s, d, z = shark[tuple([x, y])]
        
        # 새로운 x, y 계산
        left_s = s
        nx, ny = x, y

        while left_s > 0:
            if d == 1:
                move = min(left_s, nx)
                left_s -= move
                nx -= move
                
                if left_s > 0:
                    d = 2

            elif d == 2:
                move = min(left_s, (R-1)-nx)
                left_s -= move
                nx += move
                
                if left_s > 0:
                    d = 1

            elif d == 3:
                move = min(left_s, (C-1)-ny)
                left_s -= move
                ny += move

                if left_s > 0:
                    d = 4
            else:
                move = min(left_s, ny)
                left_s -= move
                ny -= move

                if left_s > 0:
                    d = 3

        target = tuple([nx, ny])
        # new_shark에 있는 경우 → 비교
        if target in new_shark:
            if new_shark[target][2] < z:
                new_shark[target] = [s, d, z]
        # 없으면 그냥 추가
        else:
            new_shark[target] = [s, d, z]

    shark = new_shark
    # print("new_shark")
    # print(new_shark)
    # print()

print(ans)