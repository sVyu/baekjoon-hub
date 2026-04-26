num = int(input())
num_list = list(map(int, input().split()))
num_list.sort()

print(sum(num_list[:-1]))