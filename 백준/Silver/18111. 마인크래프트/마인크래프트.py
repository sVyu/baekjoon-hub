import sys
input = sys.stdin.readline

n, m, b = map(int, input().split())
land_list = [0] * (n * m)
# print(land_list)
for i in range(n):
    temp_list = list(map(int, input().split()))
    for j in range(m):
        land_list[i*m+j] = temp_list[j]
# print(land_list)

# 높이별로 count한 list 생성
height_count_list = [0] * 257
for i in range(n*m): #len(land_list)
    height_count_list[land_list[i]] += 1
# print(height_count_list)

min_sum_time = sys.maxsize
max_height = 256

# 최종 높이는 land_list 내의 원소 값일 수밖에 없으므로 범위는 이하와 같음
land_list.sort()
for i in range(land_list[-1], land_list[0]-1, -1):
    sum_time = 0
    temp_b = b

    for j in range(257):
        if height_count_list[j] == 0 or i == j: continue
        else:
            if j > i:
                temp_b += height_count_list[j] * (j - i)
                sum_time += height_count_list[j] * (j - i)*2
            else: # j < i
                temp_b -= height_count_list[j] * (i - j)
                sum_time += height_count_list[j] * (i - j)
    if temp_b < 0: continue
    else:
        if min_sum_time > sum_time:
            min_sum_time = sum_time
            max_height = i

print(min_sum_time, max_height)