import sys
input = sys.stdin.readline

num_dict = dict()
sum = 0
for _ in range(10):
    num = int(input())
    sum += num

    if num in num_dict : num_dict[num] += 1
    else: num_dict[num] = 1

num_dict = sorted(num_dict.items(), key=lambda x:-x[1])
print(sum//10, num_dict[0][0], sep='\n')