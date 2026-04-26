def rotate(l:list, size, robot_check):
    # 1칸씩 회전
    tmp_l_val = l[-1]
    for idx in range(size-1, 0, -1):
        l[idx] = l[idx-1]
    l[0] = tmp_l_val

    # N번 칸 내리기
    if robot_check:
        l[-1] = 0

def move(D, robot, size, num_D0):
    # 조건에 맞게 1칸씩 이동
    for idx in range(size-1, 0, -1):
        if D[idx] != 0 and robot[idx] == 0 and robot[idx-1] != 0:
            robot[idx] = robot[idx-1]
            robot[idx-1] = 0    # 이 부분 놓침

            D[idx] -= 1
            num_D0 += check_D0(D, idx)

    # N번칸 내리기
    robot[-1] = 0

    return num_D0

def check_D0(D, idx):
    return 1 if D[idx] == 0 else 0

def solve():
    N, K = map(int, input().split())
    # Durability
    D = list(map(int, input().split()))

    num_D0 = 0
    robot = [0] * N     # 0 ~ N-1
    turn = 1

    while True:
        # 1 벨트 (&로봇) 한 칸 회전
        rotate(D, 2*N, False)
        rotate(robot, N, True)

        # 2 벨트가 회전하는 방향으로 한 칸 이동
        num_D0 = move(D, robot, N, num_D0)

        # 3 로봇 올리기
        if D[0] != 0:
            D[0] -= 1
            robot[0] = 1
            num_D0 += check_D0(D, 0)

        # 4 내구도가 0인 칸의 개수가 K개 이상이라면 과정 종료
        # print(D, robot)
        if num_D0 >= K:
            break
        turn += 1

    print(turn)

solve()