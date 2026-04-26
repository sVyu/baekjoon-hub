def rotate(board, x, di, ki, M):
    r_cnt = (M - ki) if di==0 else ki
    
    # return_r = []
    new_r = board[x][r_cnt:]
    new_r.extend(board[x][:r_cnt])
    return new_r

def solve():
    import sys
    input = sys.stdin.readline
    from collections import deque

    N, M, T = map(int, input().split())
    board = [list(map(int, input().split())) for _ in range(N)]
    # if ki >= M:
    #     ki %= M

    for _ in range(T):
        # 판 회전
        xi, di, ki = map(int, input().split())
        for x in range(xi-1, N, xi):
            board[x] = rotate(board, x, di, ki, M)
            # print(board[x])

        # print("rotate clear")
        # for x in range(N):
        #     print(board[x])
        # print()

        # 인접한 수 0 처리 - BFS
        delete_check = False
        for x in range(N):
            for y in range(M):
                num = board[x][y]
                if num == 0:
                    continue
                que = deque([[num, x, y]])
                
                while que:
                    num, kx, ky = que.popleft()
                    # if num == 0:
                    #     continue

                    # print(num, kx, ky)
                    for p_x, p_y in [[0, 1], [1, 0], [0, -1], [-1, 0]]:
                        nx, ny = kx + p_x, (ky + p_y) % M
                        # if ny == M:
                        #     ny = 0
                        # print("__", nx, ny)
                        
                        if 0 <= nx < N and 0 <= ny < M:
                            if board[nx][ny] > 0 and board[nx][ny] == num:
                                delete_check = True
                                board[kx][ky] = 0
                                board[nx][ny] = 0
                                que.append([num, nx, ny])


        # 지우지 않은 경우 -> 평균 구하고 평균보다 크면 1 빼기 아니면 1 더하기
        if not delete_check:
            # 평균 계산
            total = 0
            cnt = 0
            for x in range(N):
                for y in range(M):
                    if board[x][y] != 0:
                        total += board[x][y]
                        cnt += 1
            
            avg = total/cnt if cnt != 0 else 0

            # +1, -1
            for x in range(N):
                for y in range(M):
                    if board[x][y] > avg:
                        board[x][y] -= 1
                    elif board[x][y] > 0 and board[x][y] < avg:
                        board[x][y] += 1
    
    # 합계
    ans = 0
    for x in range(N):
        # print(board[x])
        for y in range(M):
            ans += board[x][y]
    print(ans)

solve()