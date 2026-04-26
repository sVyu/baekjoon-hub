n, c = map(int, input().split())
cart_list = list(map(int, input().split()))

cashier_number_list = [0] * c

# 0 ~ n-1 인덱스 까지는 오는 순서대로 받을 수 있음
for i in range(n):
    cashier_number_list[i] = i + 1

# 그 이후의 인덱스에 대해서는 기존 n 까지의 범위 중 최소 값을 가지는 cashier의 index 값을 이용
for i in range(n, c):
    min_seconds_index = 0
    for j in range(1, n):
        if(cart_list[min_seconds_index] > cart_list[j]): min_seconds_index = j
    cart_list[min_seconds_index] += cart_list[i]
    cashier_number_list[i] = min_seconds_index + 1

for i in range(c):
    print(cashier_number_list[i], end= ' ')
# print(cashier_number_list)