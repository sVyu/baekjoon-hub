import sys
input = sys.stdin.readline

n_list = []
for i in range(1, 9):
    n_list.append([int(input()), i])

# sort
n_list = sorted(n_list, key=lambda x:-x[0])[:5]
n_list = sorted(n_list, key=lambda x:x[1])
# print(*n_list)

# sum
sum = 0
for i in n_list:
    sum += i[0]

# print
print(sum)
for i in n_list:
    print(i[1], end=' ')