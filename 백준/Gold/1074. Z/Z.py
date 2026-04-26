import sys
input = sys.stdin.readline
# RecursionError 방지
sys.setrecursionlimit(10**6)

# 입력 처리
N, r, c = map(int, input().split())
gap = 2**N
count = 0
# 기준 점을 잡아서 위쪽 좌우 / 아래쪽 좌우를 나누기 위한 변수 
standard_x, standard_y = gap//2, gap//2

def recursion_Z(N, x, y):
    global count, standard_x, standard_y, gap
    # print("standard: ", standard_x, standard_y)
    # print(gap, N, x, y, count)
    if(N == 1):
        if(x == r and y == c): print(count)
        else: count += 1
            # print(count)
        if(x == r and y+1 == c): print(count)
        else: count += 1
        if(x+1 == r and y == c): print(count)
        else: count += 1
        if(x+1 == r and y+1 == c): print(count)
        else: count += 1
    else:
        N -= 1
        gap //= 2
        gap_div_2 = gap // 2
        # 좌상단 (standard 좌표를 기준으로 (r, c)의 위치)
        if(r < standard_x and c < standard_y):
            standard_x -= gap_div_2
            standard_y -= gap_div_2
            recursion_Z(N, x, y)
        # 우상단
        elif(r < standard_x and c >= standard_y):
            standard_x -= gap_div_2
            standard_y += gap_div_2
            count += gap ** 2
            recursion_Z(N, x, y+gap)
        # 좌하단
        elif(r >= standard_x and c < standard_y):
            standard_x += gap_div_2
            standard_y -= gap_div_2
            count += (gap ** 2) * 2
            recursion_Z(N, x+gap, y)
        # 우하단
        else:
            standard_x += gap_div_2
            standard_y += gap_div_2
            count += (gap ** 2) * 3
            recursion_Z(N, x+gap, y+gap)

recursion_Z(N, 0, 0)