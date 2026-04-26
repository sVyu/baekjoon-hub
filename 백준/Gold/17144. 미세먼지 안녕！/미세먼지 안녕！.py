import sys
input = sys.stdin.readline

R, C, T = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(R)]
inc_xy = [[0, 1], [1, 0], [0, -1], [-1, 0]]

# T초가 지난 후 구사과 방에 남아있는 미세먼지의 양을 출력
for _ in range(T):
    tmp_A = [[0]*C for _ in range(R)]

    # 확산 기준점 잡기
    fine_dust = set()
    air_filter = set()
    for x in range(R):
        for y in range(C):
            if A[x][y] > 0:
            # if A[x][y] >= 5:
                fine_dust.add(tuple([x, y]))
            elif A[x][y] == -1:
                air_filter.add(tuple([x, y]))
    # print(fine_dust)

    # 확산 구현 tmp_A에 따로 저장
    for x, y in fine_dust:
        cnt = 0
        for p_x, p_y in inc_xy:
            nx, ny = x + p_x, y + p_y
            if 0 <= nx < R and 0 <= ny < C and A[nx][ny] != -1:
                tmp_A[nx][ny] += A[x][y]//5
                cnt += 1
        tmp_A[x][y] -= (A[x][y]//5)*cnt
    
    # 미세먼지 확산 일괄 적용
    for x in range(R):
        for y in range(C):
            A[x][y] += tmp_A[x][y]
    
    # 공기청정기 작동
    cnt = 0
    for x, y in air_filter:
        # 윗칸 공기청정기
        if cnt == 0:
            # ↓
            for kx in range(x-1, -1, -1):
                A[kx+1][y] = A[kx][y]

            # ←
            for ky in range(C-1):
                A[0][ky] = A[0][ky+1]

            # ↑
            for kx in range(x):
                A[kx][C-1] = A[kx+1][C-1]

            # →
            for ky in range(C-2, -1, -1):
                A[x][ky+1] = A[x][ky]

            A[x][y] = -1
            A[x][y+1] = 0
            
        else:
            # ↑
            for kx in range(x, R-1):
                A[kx][y] = A[kx+1][y]

            # ←
            for ky in range(C-1):
                A[R-1][ky] = A[R-1][ky+1]

            # ↓
            for kx in range(R-1, x, -1):
                A[kx][C-1] = A[kx-1][C-1]

            # →
            for ky in range(C-2, -1, -1):
                A[x][ky+1] = A[x][ky]

            A[x][y] = -1
            A[x][y+1] = 0

        cnt += 1

ans = 0
for x in range(R):
    for y in range(C):
        if A[x][y] > 0:
            ans += A[x][y]
print(ans)