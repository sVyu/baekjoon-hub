import sys

# EOF(파일 끝)까지 한 꺼번에 읽어서 처리
lines = sys.stdin.readlines()
# print(lines)
for line in lines:
    dot_number_list = list(map(float, line.split()))
    # print(dot_number_list)

    # 각 line의 dots들 저장 dot_list에 저장
    dot_list = [[0] * 2 for _ in range(4)]
    for i in range(4):
        dot_list[i] = [dot_number_list[i*2], dot_number_list[i*2 + 1]]
    # print(dot_list)

    # 한 개만 있는 점들(odd_dots)과 중복되는 점(overlapped_dot)을 따로 저장
    odd_dots = []
    overlapped_dot = []
    for i in range(4):
        if(dot_list.count(dot_list[i]) == 1): odd_dots.append(dot_list[i])
        else: overlapped_dot = dot_list[i]
    # print(odd_dots)
    # print(overlapped_dot)

    # 한 개만 있는 점들을 가지고 중앙점을 구함
    standard_dot = [(odd_dots[0][0] + odd_dots[1][0])/2, (odd_dots[0][1] + odd_dots[1][1])/2]

    # required_dot : standard_dot 기준 overlapped_dot의 반대편을 구함
    required_dot = []
    for i in range(2):
        required_dot.append(2 * standard_dot[i] - overlapped_dot[i])
    
    # 답 출력
    # print(required_dot)
    print("{0:.3f} {1:.3f}".format(required_dot[0], required_dot[1]))