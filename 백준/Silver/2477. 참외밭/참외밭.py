import sys
input = sys.stdin.readline

n = int(input())
# sq_info = [[] for _ in range(5)]
sq_info = []
count_list = [0] * 5

for _ in range(6):
    temp_list = list(map(int, input().split()))
    sq_info.append(temp_list)
    count_list[temp_list[0]] += 1
# print(sq_info)
# print(count_list)

# # 모든 경우의 수 -> 동쪽/서쪽 중 1방향 2번, 남쪽/북쪽 중 1방향 2번으로 나눌 수 있음
count_1_list = [i for i in range(1, 5) if count_list[i] == 1]
k = 0 # 처음으로 1번 카운트된 숫자가 나올 때의 인덱스를 체크하는 변수
for i in range(5):
    if sq_info[i][0] in count_1_list:
        if sq_info[i+1][0] in count_1_list: k = i # %6 안 해도 됨
        else: k = 5 # sq_info[0][0], sq_info[5][0]이 0인 경우
        break
# print(first_count_1_index)

field_area = sq_info[k][1]*sq_info[(k+1)%6][1] - sq_info[(k+3)%6][1]*sq_info[(k+4)%6][1]
print(field_area * n)