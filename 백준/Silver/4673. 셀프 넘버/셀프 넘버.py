self_num_list = [False] * 10001
for i in range(1, 10001):
    num = i
    while i > 0:
        num += i % 10
        i //= 10
    #print(num)
    if num <= 10000:
        self_num_list[num] = True

for i in range(1, 10001):
    if self_num_list[i] == False:
        print(i)

