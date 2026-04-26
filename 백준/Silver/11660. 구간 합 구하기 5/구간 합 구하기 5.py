import sys
input = sys.stdin.readline

def solve():
    n, m = map(int, input().split())
    num_list = [list(map(int, input().split())) for _ in range(n)]
    dp_list = [[0] * (n+1) for _ in range(n+1)]
    
    for x in range(1, n+1):
        sum_of_num = 0
        for y in range(1, n+1):
            sum_of_num += num_list[x-1][y-1]
            dp_list[x][y] = sum_of_num + dp_list[x-1][y]
    # for y in range(n+1):
    #     print(dp_list[y])

    for _ in range(m):
        x1, y1, x2, y2 = map(int, input().split())
        ans = dp_list[x2][y2] - dp_list[x2][y1-1] - dp_list[x1-1][y2] + dp_list[x1-1][y1-1]
        print(ans)

solve()