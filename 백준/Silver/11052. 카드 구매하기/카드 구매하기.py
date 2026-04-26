num = int(input())
price_list = list(map(int, input().split()))
price_list.insert(0, 0)
# print(price_list)

dp_list = [0] * (num+1)
for i in range(1, num+1):
    for j in range(1, i+1):
        dp_list[i] = max(dp_list[i], price_list[j] + dp_list[i-j])

# print(dp_list)
print(dp_list[num])