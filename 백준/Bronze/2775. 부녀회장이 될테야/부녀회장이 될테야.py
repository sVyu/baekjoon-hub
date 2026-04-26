import sys
input = sys.stdin.readline

# 입력 처리
test_case_num = int(input())
test_case_list = []
for i in range(test_case_num):
    k = int(input())
    n = int(input())
    test_case_list.append([k, n])
# print(test_case_list)

# 제일 높은 층 (안 구해도 구현 가능)(∴ k, n 이 14 이하)
highest_floor = sorted(test_case_list, key=lambda x:-x[0])[0][0]
# print(highest_floor)

# 제일 높은 호수 (안 구해도 구현 가능)
highest_room_num = sorted(test_case_list, key=lambda x:-x[1])[0][1]

# 최대 방 호수 크기만큼 최고 층까지 0으로 초기화
residents_num_list = [[0] * highest_room_num for _ in range(highest_floor+1)]
for i in range(highest_room_num):
    residents_num_list[0][i] = i+1
# print(residents_num_list)

# 거주민 수 계산
for i in range(1, highest_floor + 1):
    residents_num_list[i][0] = 1
    for j in range(1, highest_room_num):
        residents_num_list[i][j] = residents_num_list[i][j-1] + residents_num_list[i-1][j]
# print(residents_num_list)

# 출력
for i in range(test_case_num):
    print(residents_num_list[test_case_list[i][0]][test_case_list[i][1]-1])