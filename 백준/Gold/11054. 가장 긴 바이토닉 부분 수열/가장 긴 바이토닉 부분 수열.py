import sys

list_length = int(input())
num_list = list(map(int, sys.stdin.readline().split()))

dp_list_inc = [1] * list_length # 증가 dp
dp_list_dec = [1] * list_length # 감소 dp

# 증가하는 부분
for i in range(1, list_length): # 체크 할 수
    for j in range(i): # 비교하는 수
        # 체크하는 자리 인덱스가 비교하는 수보다 크고 dp가 같다면 +1
        if((num_list[i] > num_list[j]) & (dp_list_inc[i] == dp_list_inc[j])):
            dp_list_inc[i] += 1
# print(dp_list_inc)

# 감소하는 부분, 뒤에서부터
for i in range(list_length-2, -1, -1):
    for j in range(list_length-1, i, -1):
        if((num_list[i] > num_list[j]) & (dp_list_dec[i] == dp_list_dec[j])):
            dp_list_dec[i] += 1
# print(dp_list_dec)

# 각각의 증가 감소 리스트의 합 -1
new_dp_list = [(dp_list_inc[i] + dp_list_dec[i] - 1) for i in range(list_length)]

print(max(new_dp_list))