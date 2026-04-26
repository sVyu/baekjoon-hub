num = int(input())

# 0, 1, 2, ... 를 이용해서 1을 만드는 최소한의 횟수
num_list = [0, 0, 1, 1]
for i in range(4, num+1):
    min_list = []
    if(i % 3 == 0):
        min_list.append(num_list[i//3]+1)
    if(i % 2 == 0):
        min_list.append(num_list[i//2]+1)
    min_list.append(num_list[i-1]+1)
    # print(i, min_list)
    num_list.append(min(min_list))
print(num_list[num])