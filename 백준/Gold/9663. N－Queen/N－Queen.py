def check_n_queen(N, y_list, y_check_list, x):
    global ans
    for y in range(N):
        if y_check_list[y] == False:
            y_list[x] = y
            y_check_list[y] = True

            safe_place = True
            # 서로 공격범위에 있는 칸인지 체크
            for nx in range(x):
                ny = y_list[nx]
                if abs(y - ny) == abs(x - nx):
                    safe_place = False
                    break

            if safe_place:
                if x == (N-1):
                    ans += 1
                else:
                    check_n_queen(N, y_list, y_check_list, x+1)
            # BackTracking
            y_list[x] = -1
            y_check_list[y] = False
        
def solve():
    global ans
    ans = 0
    N = int(input())
    y_list = [-1]*N
    y_check_list = [False]*N
    
    check_n_queen(N, y_list, y_check_list, 0)
    print(ans)

solve()