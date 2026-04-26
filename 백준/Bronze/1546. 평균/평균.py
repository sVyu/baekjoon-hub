num = int(input())
num_list = list(map(int, input().split()))
# print(num_list)

# 새로운 점수 : num_list[index] / max(num_list) * 100 이므로 아래는 평균
print(sum(num_list)/(max(num_list)*num) * 100)