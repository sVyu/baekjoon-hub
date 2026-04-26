import sys
input = sys.stdin.readline

for _ in range(int(input())):
    R, C = map(int, input().split())
    sum_white_chocolate, sum_black_chocolate = 0, 0
    if R > C:
        R, C = C, R
    # print("haha", R, C)
    gab = C-R
    if R >= 2:
        sum_white_chocolate = 2*(R*(R+1)*((2*R)+(3*gab)+1)//6) -R*C -gab-1
        sum_black_chocolate = 2*(R*(R+1)*(R-1))//3 + gab*R*R - gab
    # print(sum_white_chocolate, sum_black_chocolate)

    # R 값이 1인 층,
    if gab == 0:
        sum_white_chocolate += 1
    else:
        sum_white_chocolate += gab+1
        sum_black_chocolate += gab

    print(sum_white_chocolate, sum_black_chocolate)