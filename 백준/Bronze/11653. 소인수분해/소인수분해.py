num = int(input())

if num == 1:
    exit()

div = 2 # 나누는 수, divisor
num_list = []
while num > 1:
    if num % div == 0:
        num_list.append(div)
        num /= div
        continue

    elif num < div:
        break

    else:
        div += 1

# print([num_list[i] for i in range(len(num_list))])
for i in range(len(num_list)):
    print(num_list[i])