num = int(input())
a_list = list(map(int, input().split()))
b_list = list(map(int, input().split()))

new_a_list = [0] * num
c_list = [0] * num

a_list.sort(reverse=True)
# print(a_list)

# 조건 : b_list는 재배열하면 안 됨 → 하면 되게 쉬워짐
# 제일 작은 b_list index를 찾을 것
# 거기서부터 제일 큰 a_list 값을 할당할 것

for i in range(num):
    min = 101
    min_index = 0

    for j in range(len(b_list)):
        if(b_list[j] < min) & (c_list[j] == 0):
            min = b_list[j]
            min_index = j
    
    c_list[min_index] = 1
    new_a_list[min_index] = a_list[i]

sum = 0
for i in range(num):
    sum += new_a_list[i] * b_list[i]

# print(new_a_list)
print(sum)