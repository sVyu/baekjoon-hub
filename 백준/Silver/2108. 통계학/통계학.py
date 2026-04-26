import math
import sys

num = int(input())
num_list = [int(sys.stdin.readline().rstrip()) for _ in range(num)]
num_list.sort()

# 평균
print(round(sum(num_list)/len(num_list)))

# 중앙값
# 길이가 홀수인 경우
if((len(num_list) % 2) == 1): print(num_list[len(num_list)//2])
# 짝수인 경우
else: print(num_list[len(num_list)//2] + num_list[(len(num_list)//2)-1])

# 최빈값
num_count_set = {}
for i in range(len(num_list)):
    if(num_list[i] not in num_count_set): num_count_set[num_list[i]] = 1
    else: num_count_set[num_list[i]] += 1

# -x[1] : 카운트 수로 정렬, x[0] : 같은 카운트에 대해 기존 숫자 오름차순 정렬
num_count_set = sorted(num_count_set.items(), key=lambda x:(-x[1], x[0]))
if(len(num_count_set) == 1): print(num_count_set[0][0])
elif(num_count_set[0][1] == num_count_set[1][1]): print(num_count_set[1][0])
else: print(num_count_set[0][0])
# print(num_count_set)

# 범위
print(num_list[-1] - num_list[0])