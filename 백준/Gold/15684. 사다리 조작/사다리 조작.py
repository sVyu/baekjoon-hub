import sys
input = sys.stdin.readline

# 사다리 타기로 전체 i에 대해 i to i가 되는지 체크
def i_to_i(N, H, ladder):
    pos_check = True
    for i in range(1, N+1):
        res_i = i
        for res_x in range(1, H+1):
            if ladder[res_x][res_i] != 0:
                res_i = ladder[res_x][res_i]
        if res_i != i:
            pos_check = False
            break
    return pos_check

# backtracking()
def btr(N, H, ladder, plus, plus_limit):
    # copied_ladder = ladder.copy()
    copied_ladder = [[] for _ in range(H+1)]
    for x in range(1, H+1):
        copied_ladder[x] = ladder[x][:]
    plus += 1

    global ans

    # 브루트포스로 사다리 놓기
    for x in range(1, H+1):
        for y in range(1, N):
            if ans != -1:
                return
            if copied_ladder[x][y] == 0:
                # 사다리가 연속되는 경우
                if copied_ladder[x][y+1] != 0:
                    continue
                # 아닌 경우(새로 놓을 수 있는 경우)
                else:
                    copied_ladder[x][y] = y+1
                    copied_ladder[x][y+1] = y
                
                    # 사다리 개수를 아직 더 놓을 수 있는 경우
                    if plus < plus_limit:
                        btr(N, H, copied_ladder, plus, plus_limit)
                    # limit 최대치인 경우(갈 수 있나 확인)
                    else:
                        # print(x, y)
                        # for kx in range(1, H+1):
                        #     print(copied_ladder[kx])
                        # print()

                        if i_to_i(N, H, copied_ladder):
                            # print("ans", plus_limit)
                            ans = plus_limit
                            return

                    # 백트래킹
                    copied_ladder[x][y] = 0
                    copied_ladder[x][y+1] = 0

    # print()

def solve():
    N, M, H = map(int, input().split())
    # ladder = [defaultdict(int) for _ in range(H+1)]
    ladder = [[0]*(N+1) for _ in range(H+1)]
    for _ in range(M):
        a, b = map(int, input().split())
        ladder[a][b] = b+1
        ladder[a][b+1] = b

    global ans
    ans = -1

    if i_to_i(N, H, ladder):
        print(0)
    else:
        for plus_limit in range(1, 4):
            btr(N, H, ladder, 0, plus_limit)
        print(ans)

solve()