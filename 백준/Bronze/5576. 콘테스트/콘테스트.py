import sys
input = sys.stdin.readline

num_list_1 = [int(input()) for _ in range(10)]
num_list_2 = [int(input()) for _ in range(10)]

print(sum(sorted(num_list_1, reverse = True)[:3]), sum(sorted(num_list_2, reverse = True)[:3]))