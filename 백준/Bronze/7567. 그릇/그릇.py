dishes = input()
dishes_list = []
# 그릇을 하나씩 분리해서 list로
for i in range(len(dishes)):
    dishes_list.append(dishes[i])

height = 10
for i in range(len(dishes_list)-1):
    if(dishes_list[i] == dishes_list[i+1]):
        height += 5
    else:
        height += 10

print(height)