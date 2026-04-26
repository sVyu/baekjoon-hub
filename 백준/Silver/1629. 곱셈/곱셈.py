A, B, C = map(int, input().split())
num_list = [A] * 31
# num_list = [1] * 31
binary_B_list = list(map(int, bin(B)[2:]))
binary_B_list.reverse()
# print(binary_B_list)

for i in range(1, len(num_list)):
    num_list[i] = (num_list[i-1] ** 2) % C
# print(num_list)

ans = 1
for idx in range(len(binary_B_list)):
    if binary_B_list[idx] == 1:
        ans = (ans * num_list[idx]) % C
    # print(ans)
print(ans)