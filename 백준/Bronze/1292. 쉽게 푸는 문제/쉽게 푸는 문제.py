n_list, n = [], 1
while len(n_list) < 1000:
    for i in range(n):
        n_list.append(n)
    n += 1
# print(n_list)

a, b = map(int, input().split())
print(sum(n_list[a-1:b]))