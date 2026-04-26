import sys
input = sys.stdin.readline

def solve():
    N = int(input())
    board = [list(map(int, input().split())) for _ in range(N)]

    # dp 정의 : 각 좌표는 파이프의 마무리 지점에 대해서 합산
    # 0은 ㅡ,  1은 우하단 대각선, 2는 ㅣ 방향, 파이프를 합산
    dp = [[[0, 0, 0] for _ in range(N)] for _ in range(N)]
    # 0번째 행 1번째 열 0번(ㅡ)
    dp[0][1][0] = 1

    # 0번 행 초기화
    for y in range(2, N):
        if board[0][y] == 0:
            dp[0][y][0] = 1
        else:
            break

    # 1번 행부터 dp값 메모이제이션
    for x in range(1, N):
        for y in range(N):
            if board[x][y] == 0:
                dp[x][y][2] = dp[x-1][y][1] + dp[x-1][y][2]

                # 대각선은 추가로 사이드에 벽이 없는지 확인
                if y >= 2 and board[x-1][y] == board[x][y-1] == 0:
                    dp[x][y][1] = sum(dp[x-1][y-1])

                if y >= 3:
                    dp[x][y][0] = dp[x][y-1][0] + dp[x][y-1][1]

    # 확인용 코드
    # print()
    # for x in range(N):
    #     for y in range(N):
    #         print(dp[x][y], end= ' ')
    #     print()

    print(sum(dp[N-1][N-1]))

solve()